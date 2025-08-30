import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import path from 'path'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(),tailwindcss()],
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./src"),
    },
  },
  server: {
    host: '0.0.0.0',
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true,
        secure: false,
      }
    },
    strictPort: true,
    hmr: {
      port: 5173,
    },
    watch: {
      usePolling: true,
    },
      allowedHosts: [
        '5173-icxn3kjk5gz7t257iez0v-cd6068bd.manusvm.computer',
        '5173-iju4u79fkz2d4e5ly7z0z-9798f99d.manusvm.computer',
        '5173-ixhofpk9vyq9h4p9vmyzo-c615286a.manusvm.computer',
        '5173-ixo95yyxgbvfbetq667ke-6dec6db9.manus.computer'
      ]
  }
})

