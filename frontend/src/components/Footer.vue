<template>
  <footer class="bg-white border-t border-gray-200 mt-20">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div class="text-center text-gray-600">
        <p class="text-sm">
          © {{ currentYear }} Email Spam Classifier. Powered by Machine Learning.
        </p>
        <p class="text-xs mt-2 text-gray-500">
          Built with Vue.js, Node.js, and scikit-learn
        </p>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { computed } from 'vue'

const currentYear = computed(() => new Date().getFullYear())
</script>
