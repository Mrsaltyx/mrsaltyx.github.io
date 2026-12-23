---
title: Prêt à dépenser — Scoring crédit &amp; MLOps
pitch: >-
  Mise en production d'un modèle LightGBM de scoring crédit : API conteneurisée,
  tests, pipeline CI/CD, analyse de data drift et inférence optimisée ONNX.
repo: https://github.com/Mrsaltyx/pret-a-depenser-scoring-mlops
tags:
  - LightGBM
  - ONNX
  - FastAPI
  - Docker
  - Evidently
  - MLOps
metrics:
  - label: AUC holdout
    value: '0,790'
  - label: Inférence ONNX
    value: ~0,6 ms
  - label: Tests automatisés
    value: '21'
  - label: Features en entrée
    value: '402'
featured: true
order: 2
---

## Le problème

Un modèle de scoring ne vaut rien tant qu'il n'est pas servi, monitoré et maintenu. Le vrai enjeu métier ici : un faux négatif (crédit accordé à un défaillant) coûte **10 fois** un faux positif — la décision doit donc être pilotée par un seuil métier, pas par un défaut arbitraire de 0,5.

## La solution

Ce dépôt prend un LightGBM versionné (produit par une phase d'optimisation Optuna + tracking MLflow) et le met en production complète :

- **API FastAPI conteneurisée** (Docker) : validation métier stricte des 9 champs obligatoires (plages, types → 422 propres), features optionnelles via dict validé, NaN gérés nativement par LightGBM.
- **Inférence ONNX** avec repli transparent sur le pipeline sklearn : chaque réponse renvoie score, décision, seuil et temps d'inférence.
- **CI/CD GitHub Actions** : tests (pytest) → build Docker → déploiement + smoke tests (`/health`, `/predict`).
- **Monitoring réel** : chaque appel est loggé en SQLite/JSONL ; analyse de drift Evidently sur trafic simulé (2 000 requêtes, dérive injectée) ; dashboard Streamlit de suivi.

## Résultats mesurés

| Indicateur | Valeur |
|---|---|
| AUC holdout (LightGBM final) | 0,790 |
| Seuil métier optimal (FN=10 × FP=1) | 0,45 |
| Coût métier au seuil | 29 591 |
| Latence d'inférence ONNX | ~0,6 ms |

## Ce que ça démontre

Le cycle MLOps complet tel qu'il existe en entreprise : contrat d'API validé, tests de parité modèle ONNX/sklearn, observabilité de la dérive, et un arbitrage coût métier explicite et documenté.
