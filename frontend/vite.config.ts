import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// If your environment doesn't have @vitejs/plugin-react installed,
// replace this file with a minimal config and add the plugin.
// To keep everything explicit, we use the plugin below.

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173
  }
});
