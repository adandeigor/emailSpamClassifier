<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <!-- Hero Section -->
    <div class="text-center mb-16">
      <h1 class="text-5xl font-bold text-gray-900 mb-4">
        AI-Powered Email Spam Detection
      </h1>
      <p class="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
        Protect your inbox with our advanced machine learning model. 
        Trained on thousands of emails to accurately identify spam with high precision.
      </p>
      <div class="flex justify-center gap-4">
        <router-link to="/analyzer" class="btn-primary text-lg">
          Try It Now
        </router-link>
        <a href="#stats" class="btn-secondary text-lg">
          View Statistics
        </a>
      </div>
    </div>

    <!-- Features Section -->
    <div class="grid md:grid-cols-3 gap-8 mb-16">
      <div class="card text-center">
        <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold mb-2">Fast Detection</h3>
        <p class="text-gray-600">Instant analysis of email content with real-time results</p>
      </div>

      <div class="card text-center">
        <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold mb-2">High Accuracy</h3>
        <p class="text-gray-600">Trained with advanced NLP and machine learning techniques</p>
      </div>

      <div class="card text-center">
        <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold mb-2">Smart Learning</h3>
        <p class="text-gray-600">Continuously improving detection capabilities</p>
      </div>
    </div>

    <!-- Model Statistics Section -->
    <div id="stats" class="mb-16">
      <h2 class="text-3xl font-bold text-gray-900 mb-8 text-center">Model Performance</h2>
      
      <!-- Loading State -->
      <div v-if="loading" class="text-center py-12">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        <p class="mt-4 text-gray-600">Loading statistics...</p>
      </div>

      <!-- Error State -->
      <div v-else-if="error" class="card bg-red-50 border-red-200 text-center">
        <svg class="w-12 h-12 text-red-500 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
        <p class="text-red-700 font-medium">{{ error }}</p>
      </div>

      <!-- Statistics Display -->
      <div v-else-if="modelStats">
        <!-- Key Metrics -->
        <div class="grid md:grid-cols-2 gap-6 mb-8">
          <div class="stat-card">
            <div class="flex items-center justify-between">
              <div>
                <p class="text-sm font-medium text-gray-600 mb-1">Accuracy</p>
                <p class="text-4xl font-bold text-primary-600">
                  {{ (modelStats.accuracy * 100).toFixed(2) }}%
                </p>
              </div>
              <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
                <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
            </div>
            <p class="text-sm text-gray-500 mt-2">Overall model accuracy</p>
          </div>

          <div class="stat-card">
            <div class="flex items-center justify-between">
              <div>
                <p class="text-sm font-medium text-gray-600 mb-1">ROC AUC Score</p>
                <p class="text-4xl font-bold text-primary-600">
                  {{ (modelStats.roc_auc * 100).toFixed(2) }}%
                </p>
              </div>
              <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
                <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 12l3-3 3 3 4-4M8 21l4-4 4 4M3 4h18M4 4h16v12a1 1 0 01-1 1H5a1 1 0 01-1-1V4z" />
                </svg>
              </div>
            </div>
            <p class="text-sm text-gray-500 mt-2">Area under ROC curve</p>
          </div>
        </div>

        <!-- Classification Report -->
        <div class="card mb-8">
          <h3 class="text-xl font-semibold mb-4">Classification Report</h3>
          <div class="grid md:grid-cols-2 gap-6">
            <!-- Ham (Not Spam) -->
            <div class="border border-gray-200 rounded-lg p-4">
              <h4 class="font-semibold text-lg mb-3 text-green-600">Ham (Legitimate Email)</h4>
              <div class="space-y-2">
                <div class="flex justify-between">
                  <span class="text-gray-600">Precision:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['0'].precision * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">Recall:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['0'].recall * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">F1-Score:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['0']['f1-score'] * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">Support:</span>
                  <span class="font-semibold">{{ modelStats.classification_report['0'].support }}</span>
                </div>
              </div>
            </div>

            <!-- Spam -->
            <div class="border border-gray-200 rounded-lg p-4">
              <h4 class="font-semibold text-lg mb-3 text-red-600">Spam</h4>
              <div class="space-y-2">
                <div class="flex justify-between">
                  <span class="text-gray-600">Precision:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['1'].precision * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">Recall:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['1'].recall * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">F1-Score:</span>
                  <span class="font-semibold">{{ (modelStats.classification_report['1']['f1-score'] * 100).toFixed(2) }}%</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-gray-600">Support:</span>
                  <span class="font-semibold">{{ modelStats.classification_report['1'].support }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Confusion Matrix -->
        <div class="card">
          <h3 class="text-xl font-semibold mb-4">Confusion Matrix</h3>
          <div class="overflow-x-auto">
            <table class="w-full">
              <thead>
                <tr>
                  <th class="p-3 text-left"></th>
                  <th class="p-3 text-center font-semibold">Predicted Ham</th>
                  <th class="p-3 text-center font-semibold">Predicted Spam</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-t">
                  <td class="p-3 font-semibold">Actual Ham</td>
                  <td class="p-3 text-center bg-green-50 font-semibold text-green-700">
                    {{ modelStats.confusion_matrix[0][0] }}
                  </td>
                  <td class="p-3 text-center bg-red-50 font-semibold text-red-700">
                    {{ modelStats.confusion_matrix[0][1] }}
                  </td>
                </tr>
                <tr class="border-t">
                  <td class="p-3 font-semibold">Actual Spam</td>
                  <td class="p-3 text-center bg-red-50 font-semibold text-red-700">
                    {{ modelStats.confusion_matrix[1][0] }}
                  </td>
                  <td class="p-3 text-center bg-green-50 font-semibold text-green-700">
                    {{ modelStats.confusion_matrix[1][1] }}
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <p class="text-sm text-gray-500 mt-4">
            Green cells indicate correct predictions, red cells indicate errors.
          </p>
        </div>
      </div>
    </div>

    <!-- CTA Section -->
    <div class="card bg-gradient-to-r from-primary-500 to-primary-700 text-white text-center">
      <h2 class="text-3xl font-bold mb-4">Ready to Test Your Emails?</h2>
      <p class="text-lg mb-6 text-primary-50">
        Try our spam detector now and see how it performs on your email content.
      </p>
      <router-link to="/analyzer" class="inline-block px-8 py-3 bg-white text-primary-600 font-semibold rounded-lg hover:bg-gray-100 transition-colors">
        Start Analyzing
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { emailApi } from '../services/api'

const modelStats = ref(null)
const loading = ref(true)
const error = ref(null)

const fetchModelStats = async () => {
  try {
    loading.value = true
    error.value = null
    const response = await emailApi.getModelStats()
    modelStats.value = response.data
  } catch (err) {
    console.error('Error fetching model stats:', err)
    error.value = 'Failed to load model statistics. Please make sure the API is running.'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchModelStats()
})
</script>
