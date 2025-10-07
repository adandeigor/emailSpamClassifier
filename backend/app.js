require('dotenv').config();
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const { PythonShell } = require('python-shell');
const path = require('path');
const fs = require('fs');
const winston = require('winston');

// Debug: Vérifier que PYTHON_PATH est chargé
console.log('🐍 PYTHON_PATH configuré:', process.env.PYTHON_PATH || 'NON DÉFINI (utilise python3 par défaut)');

// Configuration des logs
const logger = winston.createLogger({
  level: 'info',
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.json()
  ),
  transports: [
    new winston.transports.File({ filename: 'error.log', level: 'error' }),
    new winston.transports.File({ filename: 'combined.log' })
  ]
});

// Si on est en mode développement, on affiche aussi les logs dans la console
if (process.env.NODE_ENV !== 'production') {
  logger.add(new winston.transports.Console({
    format: winston.format.simple(),
  }));
}

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(helmet());
app.use(cors());
app.use(express.json({ limit: '10kb' }));
app.use(express.urlencoded({ extended: true, limit: '10kb' }));

// Logging des requêtes en mode développement
if (process.env.NODE_ENV !== 'production') {
  app.use(morgan('dev'));
}

// Routes
app.get('/api/health', (req, res) => {
  res.status(200).json({
    status: 'success',
    message: 'API is running',
    timestamp: new Date().toISOString()
  });
});

// Endpoint pour la prédiction
app.post('/api/predict', async (req, res) => {
  try {
    logger.info('=== DÉBUT DE LA REQUÊTE /api/predict ===');
    logger.info('Request body:', req.body);
    
    const { email } = req.body;
    
    if (!email) {
      logger.warn('Email manquant dans la requête');
      return res.status(400).json({
        status: 'error',
        message: 'Email text is required'
      });
    }

    logger.info('Email reçu, longueur:', email.length);

    // Options pour exécuter le script Python
    const scriptPath = path.join(__dirname, '../ml_model');
    logger.info('Script path:', scriptPath);
    logger.info('Python path:', process.env.PYTHON_PATH || 'python3');
    
    const options = {
      mode: 'json',
      pythonPath: process.env.PYTHON_PATH || 'python3',
      pythonOptions: ['-u'], // unbuffered output
      scriptPath: scriptPath,
      args: [email],
      timeout: 30000 // timeout de 30 secondes
    };

    logger.info('Options PythonShell configurées');
    logger.info('Lancement du script Python predict.py...');

    // Exécution du script Python pour la prédiction avec Promise
    const prediction = await new Promise((resolve, reject) => {
      const pyshell = new PythonShell('predict.py', options);
      let resultData = null;
      
      // Capturer stderr pour les logs de debug
      pyshell.on('stderr', (stderr) => {
        logger.info('🐍 Python stderr:', stderr);
      });
      
      // Capturer stdout (le résultat JSON)
      pyshell.on('message', (message) => {
        logger.info('🐍 Python stdout (message):', message);
        resultData = message; // Le dernier message sera le résultat
      });
      
      // Fin du script
      pyshell.end((err, code, signal) => {
        if (err) {
          logger.error('❌ ERREUR PythonShell:', {
            message: err.message,
            code: code,
            signal: signal,
            stack: err.stack,
            traceback: err.traceback
          });
          reject(err);
        } else {
          logger.info('✅ Script Python exécuté avec succès');
          logger.info('Code de sortie:', code);
          logger.info('Résultat final:', resultData);
          resolve(resultData);
        }
      });
    });
    
    logger.info('Promise résolue, traitement des résultats...');
    logger.info('Prediction extraite:', prediction);
    
    res.status(200).json({
      status: 'success',
      data: prediction
    });
    
    logger.info('=== FIN DE LA REQUÊTE /api/predict (SUCCESS) ===');
  } catch (error) {
    logger.error('❌ ERREUR DANS /api/predict:', {
      message: error.message,
      stack: error.stack,
      name: error.name
    });
    
    res.status(500).json({
      status: 'error',
      message: 'An error occurred while processing your request',
      error: error.message
    });
    
    logger.info('=== FIN DE LA REQUÊTE /api/predict (ERROR) ===');
  }
});

// Endpoint pour les statistiques du modèle
app.get('/api/model/stats', (req, res) => {
  try {
    const metricsPath = path.join(__dirname, '../ml_model/model/metrics.json');
    
    if (!fs.existsSync(metricsPath)) {
      return res.status(404).json({
        status: 'error',
        message: 'Model metrics not found. Please train the model first.'
      });
    }
    
    const metrics = JSON.parse(fs.readFileSync(metricsPath, 'utf-8'));
    
    res.status(200).json({
      status: 'success',
      data: metrics
    });
  } catch (error) {
    logger.error('Error fetching model stats:', error);
    res.status(500).json({
      status: 'error',
      message: 'Error fetching model statistics',
      error: error.message
    });
  }
});

// Gestion des erreurs 404
app.all('*', (req, res) => {
  res.status(404).json({
    status: 'error',
    message: `Can't find ${req.originalUrl} on this server!`
  });
});

// Gestion des erreurs globales
app.use((err, req, res, next) => {
  err.statusCode = err.statusCode || 500;
  err.status = err.status || 'error';

  logger.error(`${err.statusCode} - ${err.message} - ${req.originalUrl} - ${req.method} - ${req.ip}`);
  
  res.status(err.statusCode).json({
    status: err.status,
    message: err.message
  });
});

// Démarrage du serveur
const server = app.listen(PORT, () => {
  logger.info(`Server running on port ${PORT}`);
  console.log(`Server running on http://localhost:${PORT}`);
});

// Gestion des erreurs non capturées
process.on('unhandledRejection', (err) => {
  logger.error('UNHANDLED REJECTION! 💥 Shutting down...');
  logger.error('Error details:', {
    name: err.name,
    message: err.message,
    stack: err.stack
  });
  
  server.close(() => {
    process.exit(1);
  });
});

process.on('SIGTERM', () => {
  logger.info('👋 SIGTERM RECEIVED. Shutting down gracefully');
  server.close(() => {
    logger.info('💥 Process terminated!');
  });
});

module.exports = app;
