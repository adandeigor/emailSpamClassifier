<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <!-- Header -->
    <div class="text-center mb-12">
      <h1 class="text-4xl font-bold text-gray-900 mb-4">Email Spam Analyzer</h1>
      <p class="text-lg text-gray-600">
        Paste your email content below to check if it's spam or legitimate
      </p>
    </div>

    <!-- Input Section -->
    <div class="card mb-8">
      <label for="email-input" class="block text-sm font-medium text-gray-700 mb-2">
        Email Content
      </label>
      <textarea
        id="email-input"
        v-model="email"
        rows="8"
        class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent resize-none"
        placeholder="Enter or paste your email content here..."
        :disabled="analyzing"
      ></textarea>
      
      <div class="flex items-center justify-between mt-4">
        <p class="text-sm text-gray-500">
          {{ email.length }} characters
        </p>
        <div class="flex gap-3">
          <button
            @click="clearInput"
            class="px-4 py-2 text-gray-600 hover:text-gray-800 font-medium transition-colors"
            :disabled="analyzing || !email"
          >
            Clear
          </button>
          <button
            @click="analyzeEmail"
            class="btn-primary"
            :disabled="analyzing || !email.trim()"
          >
            <span v-if="analyzing" class="flex items-center">
              <svg class="animate-spin -ml-1 mr-2 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Analyzing...
            </span>
            <span v-else>Analyze Email</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Error Message -->
    <div v-if="error" class="card bg-red-50 border-red-200 mb-8">
      <div class="flex items-start">
        <svg class="w-6 h-6 text-red-500 mt-0.5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
        <div>
          <h3 class="text-red-800 font-semibold">Error</h3>
          <p class="text-red-700 mt-1">{{ error }}</p>
        </div>
      </div>
    </div>

    <!-- Results Section -->
    <div v-if="result" class="space-y-6">
      <!-- Main Result Card -->
      <div 
        class="card border-2 transition-all duration-300"
        :class="result.is_spam ? 'border-red-500 bg-red-50' : 'border-green-500 bg-green-50'"
      >
        <div class="flex items-center justify-between mb-4">
          <div class="flex items-center">
            <div 
              class="w-16 h-16 rounded-full flex items-center justify-center mr-4"
              :class="result.is_spam ? 'bg-red-100' : 'bg-green-100'"
            >
              <svg 
                v-if="result.is_spam" 
                class="w-8 h-8 text-red-600" 
                fill="none" 
                stroke="currentColor" 
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
              <svg 
                v-else 
                class="w-8 h-8 text-green-600" 
                fill="none" 
                stroke="currentColor" 
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div>
              <h2 class="text-2xl font-bold" :class="result.is_spam ? 'text-red-700' : 'text-green-700'">
                {{ result.is_spam ? 'SPAM DETECTED' : 'LEGITIMATE EMAIL' }}
              </h2>
              <p class="text-sm" :class="result.is_spam ? 'text-red-600' : 'text-green-600'">
                {{ result.is_spam ? 'This email appears to be spam' : 'This email appears to be legitimate' }}
              </p>
            </div>
          </div>
        </div>

        <!-- Confidence Bars -->
        <div class="space-y-4">
          <div>
            <div class="flex justify-between mb-2">
              <span class="text-sm font-medium text-gray-700">Spam Probability</span>
              <span class="text-sm font-semibold text-red-600">{{ (result.spam_probability * 100).toFixed(2) }}%</span>
            </div>
            <div class="w-full bg-gray-200 rounded-full h-3">
              <div 
                class="bg-red-500 h-3 rounded-full transition-all duration-500"
                :style="{ width: (result.spam_probability * 100) + '%' }"
              ></div>
            </div>
          </div>

          <div>
            <div class="flex justify-between mb-2">
              <span class="text-sm font-medium text-gray-700">Ham Probability</span>
              <span class="text-sm font-semibold text-green-600">{{ (result.ham_probability * 100).toFixed(2) }}%</span>
            </div>
            <div class="w-full bg-gray-200 rounded-full h-3">
              <div 
                class="bg-green-500 h-3 rounded-full transition-all duration-500"
                :style="{ width: (result.ham_probability * 100) + '%' }"
              ></div>
            </div>
          </div>
        </div>
      </div>

      <!-- Recommendation Card -->
      <div class="card bg-blue-50 border border-blue-200">
        <div class="flex items-start">
          <svg class="w-6 h-6 text-blue-500 mt-0.5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <div>
            <h3 class="text-blue-900 font-semibold mb-2">Recommendation</h3>
            <p class="text-blue-800" v-if="result.is_spam">
              This email has been classified as spam. Be cautious of:
            </p>
            <p class="text-blue-800" v-else>
              This email appears legitimate. However, always:
            </p>
            <ul class="list-disc list-inside mt-2 text-blue-700 space-y-1">
              <li v-if="result.is_spam">Suspicious links or attachments</li>
              <li v-if="result.is_spam">Requests for personal information</li>
              <li v-if="result.is_spam">Urgent or threatening language</li>
              <li v-if="!result.is_spam">Verify sender's email address</li>
              <li v-if="!result.is_spam">Be cautious with links and attachments</li>
              <li v-if="!result.is_spam">Look for signs of phishing</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Try Another Button -->
      <div class="text-center">
        <button
          @click="resetAnalysis"
          class="btn-secondary"
        >
          Analyze Another Email
        </button>
      </div>
    </div>

    <!-- Example Emails -->
    <div v-if="!result" class="mt-12">
      <h3 class="text-lg font-semibold text-gray-900 mb-4">Try These Examples:</h3>
      <div class="grid md:grid-cols-2 gap-4">
        <button
          @click="loadExample(exampleSpam)"
          class="card text-left hover:shadow-md transition-shadow"
        >
          <div class="flex items-start">
            <div class="w-10 h-10 bg-red-100 rounded-lg flex items-center justify-center mr-3 flex-shrink-0">
              <svg class="w-5 h-5 text-red-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
            </div>
            <div>
              <h4 class="font-semibold text-gray-900 mb-1">Example Spam</h4>
              <p class="text-sm text-gray-600 line-clamp-2">{{ exampleSpam }}</p>
            </div>
          </div>
        </button>

        <button
          @click="loadExample(exampleHam)"
          class="card text-left hover:shadow-md transition-shadow"
        >
          <div class="flex items-start">
            <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center mr-3 flex-shrink-0">
              <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div>
              <h4 class="font-semibold text-gray-900 mb-1">Example Legitimate</h4>
              <p class="text-sm text-gray-600 line-clamp-2">{{ exampleHam }}</p>
            </div>
          </div>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { emailApi } from '../services/api'

const email = ref('')
const result = ref(null)
const analyzing = ref(false)
const error = ref(null)

const exampleSpam = "URGENT! You've won $1,000,000! Click here NOW to claim your prize! Limited time offer! Act fast!"
const exampleHam = "Hi, I hope this email finds you well. I wanted to follow up on our meeting yesterday regarding the project timeline. Could we schedule a call next week to discuss the next steps? Thanks!"

const analyzeEmail = async () => {
  if (!email.value.trim()) return

  try {
    analyzing.value = true
    error.value = null
    result.value = null

    const response = await emailApi.predict(email.value)
    result.value = response.data
  } catch (err) {
    console.error('Error analyzing email:', err)
    error.value = 'Failed to analyze email. Please make sure the API is running and try again.'
  } finally {
    analyzing.value = false
  }
}

const clearInput = () => {
  email.value = ''
  result.value = null
  error.value = null
}

const resetAnalysis = () => {
  result.value = null
  error.value = null
  email.value = ''
}

const loadExample = (example) => {
  email.value = example
  result.value = null
  error.value = null
}
</script>
