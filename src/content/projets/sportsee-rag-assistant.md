---
title: Sportsee RAG Assistant
pitch: >-
  Évaluation mesurée d'un assistant RAG sur des documents Reddit sportifs :
  22 questions de test, métriques RAGAS (fidélité, pertinence, précision/rappel
  du contexte), comparaison baseline vs agent outillé — et un protocole honnête
  sur ses limites.
repo: https://github.com/Mrsaltyx/sportsee-rag-assistant
tags:
  - Python
  - RAG
  - LLM
  - RAGAS
  - FAISS
metrics:
  - label: Fidélité (baseline → agent)
    value: 0,57 → 0,77
  - label: Pertinence (baseline → agent)
    value: 0,41 → 0,63
  - label: Questions de test
    value: '22'
  - label: Qualité
    value: 11 tests CI hors-ligne
featured: false
order: 4
---

## Le problème

« Évaluer les performances d'un LLM » est vite réduit à une démo subjective. La vraie question : **comment mesurer objectivement** qu'une architecture RAG améliore les réponses — et à quel prix en latence ?

## La solution

Un assistant RAG complet (indexation FAISS, chaîne de retrieval, génération via API compatible OpenAI) soumis à un protocole d'évaluation reproductible :

- **22 questions de test** structurées, évaluées par métriques RAGAS (fidélité, pertinence, précision et rappel du contexte).
- **Comparaison appariée** baseline vs agent outillé : fidélité 0,5691 → **0,7720**, pertinence 0,4083 → **0,6319** ; sur les questions numériques, précision du contexte 0,05 → **1,00**.
- **Coût mesuré** : la qualité se paie en latence (29,5 s → 66,0 s par question) — le compromis est documenté, pas caché.
- Protocole honnête : few-shot leakage signalé, juge LLM stochastique, absence d'held-out — les limites sont écrites noir sur blanc.

## Ce que ça démontre

La compétence clé d'un profil IA : **évaluer avant d'affirmer**. Un pipeline RAG c'est bien ; un pipeline RAG dont l'apport est quantifié sur un protocole reproductible, avec ses limites, c'est ce qu'on attend en conditions réelles.
