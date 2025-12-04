import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/start': 'http://localhost:5000',
      '/action': 'http://localhost:5000',
      '/map': 'http://localhost:5000',
      '/session': 'http://localhost:5000',
      '/kiro-files': 'http://localhost:5000',
      '/themes': 'http://localhost:5000'
    }
  }
})
