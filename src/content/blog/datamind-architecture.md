---
title: 'DataMind AI : concevoir un agent d''analyse qui survit sans LLM'
description: >-
  Tool-calling, mode dégradé, métriques de tokens — les trois décisions
  d'architecture qui rendent un agent LLM utilisable en conditions réelles.
pubDate: 2026-12-23
tags:
  - llm
  - agents
  - fastapi
  - architecture
---

Les démos d'agents LLM ont un point commun : elles supposent que le modèle répond toujours, vite et bien. En conditions réelles, le LLM est indisponible, lent, ou hors budget. DataMind AI, mon assistant d'analyse de données, part de l'hypothèse inverse — et c'est ce qui le rend utilisable.

## Décision 1 — un périmètre outillé, pas une conversation libre

L'agent ne « répond pas » : il choisit parmi **12 outils** (statistiques, corrélations, visualisations Plotly, preprocessing, entraînement de baseline, génération de notebook Kaggle). Le langage naturel sert d'intention, l'outil sert de garantie. Le résultat est reproductible, testable, et les échecs deviennent des erreurs d'outil — pas des hallucinations.

## Décision 2 — le mode dégradé comme mode principal

Au démarrage, le bootstrap détecte ce qui est disponible : Ollama local ? Clé API distante ? Rien ?

- **Sans LLM** : EDA automatique, visualisations et entraînement ML fonctionnent. Le chat affiche un message d'aide au lieu de planter.
- **Avec LLM** : le chat s'active, pilotant les mêmes outils.

Conséquence directe : l'application est déployable partout, y compris sur un poste sans GPU ni budget API.

## Décision 3 — mesurer les tokens comme on mesure la latence

Chaque requête LLM consigne ses tokens dans un fichier JSONL, exposés via `GET /api/metrics`. Les optimisations de contexte (résumé de schéma, historique tronqué) ne se discutent plus au feeling : elles se mesurent, version après version.

## Le résultat

Une application qu'on lance en une commande, dont le cœur analytique est testé par pytest, et dont l'agent est un module interchangeable — pas une dépendance vitale. C'est, à mon sens, la différence entre une démo LLM et un produit.
