---
title: DataMind AI
pitch: >-
  Assistant d'analyse de données propulsé par l'IA : chargez un CSV, discutez
  avec vos données en français, obtenez visualisations interactives, statistiques
  — et entraînez de vrais modèles ML en un clic.
repo: https://github.com/Mrsaltyx/datamind-ai
tags:
  - Python
  - FastAPI
  - Vue 3
  - LLM
  - scikit-learn
  - Docker
metrics:
  - label: Outils d'analyse de l'agent
    value: '12'
  - label: Démarrage
    value: 1 commande
  - label: Backend / Frontend
    value: FastAPI · Vue 3
  - label: Qualité
    value: pytest + CI GitHub Actions
featured: true
order: 1
---

## Le problème

L'analyse exploratoire d'un CSV est répétitive : statistiques descriptives, corrélations, distributions, choix du bon modèle… Les outils « chat with your data » existants font de la démo mais rarement du ML mesuré, et tombent en panne dès que le LLM est indisponible.

## La solution

DataMind AI est une application full-stack où un agent LLM pilote **12 outils d'analyse** (pandas, Plotly, preprocessing, advisor ML, génération de notebook Kaggle) pour répondre en langage naturel — tout en gardant un **mode dégradé complet** : EDA, visualisations et entraînement de baselines scikit-learn fonctionnent sans aucun LLM.

- **EDA automatique** en un clic : statistiques, corrélations, distributions, outliers.
- **ML réel** : entraînement de baselines (régression logistique / ridge) avec métriques mesurées par validation croisée — F1, ROC-AUC, RMSE, R² ± écart-type.
- **Métriques de tokens LLM** persistées pour mesurer l'apport réel des optimisations de contexte au fil des versions.
- **Deux providers** : Ollama local ou API distante compatible OpenAI, basculables en temps réel depuis l'interface.

## Architecture

```text
src/datamind/
  api/        # FastAPI : routers, schemas ; sert aussi le frontend buildé
  agent/      # boucle agent tool-calling (prompt system inclus)
  providers/  # abstraction LLM : Ollama / distant
  analysis/   # 12 outils d'analyse, EDA, preprocessing, advisor ML
  ml/         # entraînement de baselines mesurées en CV
  core/       # config, sessions SQLite, bootstrap auto-détection LLM
```

Le bootstrap détecte au démarrage ce qui est disponible (Ollama ? clé API ?) et s'adapte : mode dégradé = EDA + ML sans LLM.

## Ce que ça démontre

Conception d'un agent LLM en production (tool-calling, gestion de contexte, mesure des coûts), une API FastAPI disciplinée (Pydantic v2, sessions SQLite asynchrones) et un frontend Vue 3 moderne — le tout livrable en une commande, avec ou sans GPU.
