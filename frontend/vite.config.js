import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 12001,
    host: true,
    strictPort: true,
    allowedHosts: true,
    cors: true,
    proxy: {
      '/health': 'https://work-1-xygbavqokluxeivs.prod-runtime.all-hands.dev',
      '/session': 'https://work-1-xygbavqokluxeivs.prod-runtime.all-hands.dev',
      '/upload': 'https://work-1-xygbavqokluxeivs.prod-runtime.all-hands.dev',
      '/query': 'https://work-1-xygbavqokluxeivs.prod-runtime.all-hands.dev',
    },
  },
})
