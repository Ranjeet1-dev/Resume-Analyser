import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  // The backend's CORS config only allows this port, so fail rather than drift.
  server: { port: 5173, strictPort: true },
})
