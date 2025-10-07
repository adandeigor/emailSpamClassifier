import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Analyzer from '../views/Analyzer.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/analyzer',
    name: 'Analyzer',
    component: Analyzer
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
