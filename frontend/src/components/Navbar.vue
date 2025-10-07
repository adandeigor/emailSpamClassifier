<template>
  <nav class="bg-white shadow-sm border-b border-gray-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-16">
        <!-- Logo et titre -->
        <router-link to="/" class="flex items-center space-x-3 group">
          <div class="w-10 h-10 bg-gradient-to-br from-primary-500 to-primary-700 rounded-lg flex items-center justify-center group-hover:scale-105 transition-transform">
            <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
          </div>
          <span class="text-xl font-bold text-gray-900">Email Spam Classifier</span>
        </router-link>

        <!-- Navigation -->
        <div class="flex items-center space-x-4">
          <router-link 
            to="/" 
            class="px-4 py-2 text-gray-700 hover:text-primary-600 font-medium transition-colors"
            :class="{ 'text-primary-600': $route.path === '/' }"
          >
            Home
          </router-link>
          <router-link 
            to="/analyzer" 
            class="btn-primary"
          >
            Analyze Email
          </router-link>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
</script>
