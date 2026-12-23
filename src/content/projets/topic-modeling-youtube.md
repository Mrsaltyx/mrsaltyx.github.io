---
title: Topic Modeling YouTube
pitch: >-
  Plateforme d'extraction et d'analyse des thématiques de commentaires YouTube :
  scraping parallèle, BERTopic (UMAP + HDBSCAN), représentations lisibles par MMR
  et filtres grammaticaux, visualisations interactives.
repo: https://github.com/Mrsaltyx/topic_modeling_youtube
tags:
  - Python
  - BERTopic
  - UMAP
  - FastAPI
  - Plotly
metrics:
  - label: Découverte de topics
    value: automatique
  - label: Embedding
    value: multilingue (MiniLM)
  - label: Lisibilité
    value: MMR + PoS
  - label: Interface
    value: dashboard interactif
featured: true
order: 3
---

## Le problème

Comprendre de quoi parlent réellement des milliers de commentaires YouTube — sans les lire un par un et sans imposer de catégories figées à l'avance.

## La solution

Une application full-stack qui découvre les thématiques de façon non supervisée :

- **Extraction parallèle** des commentaires de plusieurs vidéos/chaînes (`yt-dlp`).
- **BERTopic** (UMAP + HDBSCAN) pour découvrir automatiquement les groupes de sujets, avec suivi de progression de l'entraînement en arrière-plan.
- **Lisibilité des topics** : représentations par *Maximal Marginal Relevance* (diversité) et filtrage grammatical (Part-of-Speech) pour des intitulés propres.
- **Prédiction** de la thématique de nouveaux commentaires avec seuil de confiance.
- **Interface web** avec visualisations Plotly interactives, servie par une API FastAPI.

## Ce que ça démontre

Une chaîne NLP complète et non supervisée — du scraping à la visualisation — avec un soin particulier porté à l'interprétabilité des résultats, le point faible classique du topic modeling.
