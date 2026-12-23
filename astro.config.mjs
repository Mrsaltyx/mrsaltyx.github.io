// @ts-check
import { defineConfig } from 'astro/config';

// Sur GitHub Pages, le base path vient de l'action configure-pages
// ('/.github.io' pour le dépôt '.github.io', '' si le dépôt est renommé
// 'mrsaltyx.github.io' ou si un domaine personnalisé est branché).
const base = process.env.PAGES_BASE || '/';

export default defineConfig({
  site: 'https://mrsaltyx.github.io',
  base,
});
