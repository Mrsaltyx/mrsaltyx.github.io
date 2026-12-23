# Thomas Thouvenin — Portfolio

> Consultant Data Science & Ingénierie IA — [mrsaltyx.github.io/.github.io](https://mrsaltyx.github.io/.github.io/)

Site généré avec [Astro](https://astro.build), hébergé gratuitement sur GitHub Pages.

## Contenu

- **Accueil** — positionnement, 3 projets phares avec métriques, expertise, parcours, contact.
- **Projets** — études de cas complètes (problème, solution, architecture, résultats mesurés).
- **Blog** — notes d'ingénierie (Markdown, content collections avec schémas validés).

Les contenus vivent dans `src/content/projets/` et `src/content/blog/` : ajouter un fichier `.md`
au bon format suffit à publier une page.

## Développement

```bash
npm install
npm run dev      # serveur de dev
npm run build    # génère dist/
npm run preview  # prévisualise le build
```

## Déploiement

Le workflow `.github/workflows/deploy.yml` construit et publie sur GitHub Pages à chaque push
sur `main`. Le `base` path est détecté automatiquement (`PAGES_BASE`) :

- dépôt renommé `mrsaltyx.github.io` → `https://mrsaltyx.github.io` (recommandé) ;
- dépôt `.github.io` actuel → `https://mrsaltyx.github.io/.github.io/` ;
- domaine personnalisé → renseigner `site` dans `astro.config.mjs` et `base: '/'`.

## Démos live

Les études de cas prévoient un champ `demo` (frontmatter de chaque projet). Tant qu'il est vide,
les cartes affichent « démo live · bientôt ». Une fois les démos déployées (Hugging Face Spaces /
Streamlit Cloud), renseigner l'URL dans le fichier Markdown du projet suffit.

## À compléter

- [ ] Lien LinkedIn exact (hero + contact) — actuellement générique.
- [ ] Adresse email de contact réelle.
- [ ] Captures d'écran / GIF des projets dans les études de cas.
- [ ] Renommage du dépôt en `mrsaltyx.github.io` (paramètres GitHub) pour une URL propre.
- [ ] Optionnel : domaine personnalisé (~12 €/an).
