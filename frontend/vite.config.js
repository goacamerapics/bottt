import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    host: true,
    strictPort: false,
    allowedHosts: true,
    cors: true,
    proxy: {
      '/health': 'https://work-1-idzdvfieczqnvaxr.prod-runtime.all-hands.dev',
      '/session': 'https://work-1-idzdvfieczqnvaxr.prod-runtime.all-hands.dev',
      '/upload': 'https://work-1-idzdvfieczqnvaxr.prod-runtime.all-hands.dev',
      '/query': 'https://work-1-idzdvfieczqnvaxr.prod-runtime.all-hands.dev',
    },
  },
})
