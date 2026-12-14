import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    // Terraform uploads frontend/build via terraform/frontend_upload.tf.
    outDir: 'build',
    // Amplify components make the JS bundle about 800 kB. Suppress the size warning.
    chunkSizeWarningLimit: 1000,
  },
});
