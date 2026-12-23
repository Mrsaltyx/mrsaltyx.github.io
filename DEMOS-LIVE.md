# Déploiement des démos live — guide pas à pas

Objectif : rendre cliquables les 3 projets phares du portfolio. Hébergement cible :
**Hugging Face Spaces** (gratuit, CPU 16 Go RAM, compatible Docker) — coût **0 €**.

Une fois une démo en ligne, renseigner son URL dans le frontmatter du projet
(`src/content/projets/<projet>.md`, champ `demo:`) : la carte affiche alors le
bouton « Démo live » automatiquement.

---

## 1. Prêt à dépenser — Scoring crédit (le plus simple)

API FastAPI + modèle ONNX léger : démarrage rapide, idéal pour un Space Docker.

1. Créer un compte sur [huggingface.co](https://huggingface.co), puis
   **New Space** → SDK **Docker** → nom : `pret-a-depenser-scoring`.
2. Cloner le Space (`git clone https://huggingface.co/spaces/<user>/pret-a-depenser-scoring`)
   et y copier depuis le dépôt du projet :
   - `api/`, `models/`, `requirements-api.txt`
   - le `Dockerfile` existant (vérifier qu'il expose le port 7860 : ajouter
     `CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "7860"]`)
3. Push → le build se lance ; l'API + Swagger UI sont visibles directement.
4. Ajouter le champ `demo: https://huggingface.co/spaces/<user>/pret-a-depenser-scoring`
   dans `src/content/projets/pret-a-depenser.md`.

Points forts à montrer dans le portfolio : `POST /predict` testable depuis le Swagger
intégré, réponse avec score/décision/latence, `GET /health`.

## 2. DataMind AI (FastAPI + Vue, mode dégradé inclus)

1. **New Space** → SDK **Docker** → nom : `datamind-ai`.
2. Le dépôt a déjà un `Dockerfile` complet. Adapter si besoin le port d'écoute à 7860.
3. Le mode dégradé (EDA + ML sans LLM) fonctionne tel quel — parfait pour le free tier.
4. Optionnel : ajouter une clé API compatible OpenAI en **secret** du Space
   (Settings → Secrets : `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL`)
   pour activer le chat. Ne jamais committer de clé.
5. Renforcer le healthcheck : vérifier que l'UI se charge en < ~30 s (limite HF).

## 3. Topic Modeling YouTube (le plus visuel, un risque à gérer)

BERTopic + UMAP/HDBSCAN : démarrage lent mais fonctionnel sur CPU (16 Go free tier).

**Risque principal** : le scraping `yt-dlp` depuis l'IP d'un datacenter est souvent
bloqué par YouTube → la démo « coller une URL » peut échouer en production.

**Mitigation recommandée** : embarquer dans le Space un **jeu pré-calculé**
(ex. commentaires déjà extraits d'une chaîne + modèle entraîné sérialisé) pour que
la démo fonctionne sans scraping, et garder le scraping live en option.

1. Générer un artefact de démo : dataset CSV + modèle BERTopic sauvegardé
   (`joblib`/pickle), commités dans le Space ou téléchargeables depuis un
   dataset HF public.
2. **New Space** → SDK **Docker** → nom : `topic-modeling-youtube-demo`,
   avec un point d'entrée qui charge l'artefact au démarrage.
3. Ajouter le champ `demo:` correspondant dans `src/content/projets/topic-modeling-youtube.md`.

## Alternatives (toutes gratuites)

| Plateforme | Bon pour | Limite |
|---|---|---|
| Hugging Face Spaces (CPU) | Les 3 projets | Cold start après inactivité |
| Streamlit Community Cloud | Dashboards Streamlit (monitoring scoring) | Réservé aux apps Streamlit |
| Render (free) | API avec sleeps | Spin down après 15 min d'inactivité |
| Vercel | Frontend statique | Pas de backend Python long |

## Checklist finale

- [ ] 3 Spaces créés, buildés, healthchecks OK
- [ ] Champs `demo:` renseignés dans les 3 fichiers de `src/content/projets/`
- [ ] `npm run build` puis vérification que les boutons « Démo live » apparaissent
- [ ] Captures d'écran / GIF courts de chaque démo pour les études de cas
