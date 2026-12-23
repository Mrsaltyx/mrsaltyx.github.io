---
title: Kaggle S6E9 — Electric Vehicle Purchases
pitch: >-
  Compétition tabulaire Kaggle Playground (3 575 équipes) : prédire l'achat d'un
  véhicule électrique. Méta-stack de 50+ modèles OOF, déduplication de features
  corrélées, CV figée — 46e au classement final (top 1,29 %).
repo: https://github.com/Mrsaltyx/kaggle-s6e9
tags:
  - Python
  - LightGBM
  - CatBoost
  - Stack
  - Kaggle
metrics:
  - label: Classement final
    value: 46e / 3 575
  - label: Score privé (ROC AUC)
    value: '0,94567'
  - label: Top
    value: 1,29 %
  - label: Kernels itérés
    value: '11'
featured: false
order: 5
---

## Le problème

Classification binaire déséquilibrée (17,5 % de positifs) sur des données synthétiques : tout le monde a les mêmes features, ce qui fait la différence c'est la **discipline de validation** et l'exploitation propre de la corrélation entre features.

## La solution

- **Méta-stack** : 50+ modèles membres entraînés en out-of-fold, combinés par régression logistique.
- **Déduplication** des features quasi-parfaitement corrélées (Spearman 0,9995) pour stabiliser le stack.
- **CV figée** : StratifiedKFold(5, seed 42) — aucune fuite, scores reproductibles.
- **11 itérations de kernels** documentées dans un journal (scores OOF, décisions, erreurs).

## Résultats vérifiés

| Indicateur | Valeur |
|---|---|
| Classement final | **46e / 3 575** (top 1,29 %) |
| Score privé (v10) | **0,94567** |
| Score public | 0,94677 |

Preuve vérifiable dans le dépôt (`docs/leaderboard_proof.md` : sources CLIST + page compétition + méthode de re-vérification).

## Ce que ça démontre

Pas un modèle magique : un **processus**. Seeds fixes, journal d'itérations, refus des blends non validables honnêtement — la compétition comme discipline d'ingénierie.
