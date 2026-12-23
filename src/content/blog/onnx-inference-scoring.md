---
title: '~0,6 ms : ce que l''inférence ONNX a changé pour mon scoring crédit'
description: >-
  Exporter un LightGBM en ONNX, prouver la parité par des tests, et découvrir
  que le vrai goulot d'étranglement n'était pas le modèle mais pandas.
pubDate: 2026-12-23
tags:
  - onnx
  - mlops
  - fastapi
  - optimisation
---

Mon API de scoring crédit servait un LightGBM de 800 arbres et 402 features. Elle répondait — mais personne ne savait *combien de temps* elle mettait, ni où partait ce temps. J'ai profilé, converti le modèle en ONNX, et la latence d'inférence mesurée par requête dans les logs de production est tombée autour de **0,6–0,9 ms**. Voici ce que le chemin m'a appris.

## Le modèle n'était pas le problème

Première surprise du profiling (cProfile, 200 itérations) : **84 % du temps cumulé** du chemin API naïf partait dans `DataFrame.apply(pd.to_numeric)` — la coercion des 402 colonnes, ligne par ligne. Construction du DataFrame depuis le dict JSON, réindexation, coercion : ~15 ms de plomberie pandas pour ~3 ms de `predict_proba`.

Le correctif coûte dix lignes : construire directement un `np.array` float32 (1 × 402) dans l'ordre exact des colonnes déclaré dans `features.json`, les features absentes restant `np.nan` — que LightGBM et ONNX gèrent nativement. Temps de préparation : 0,053 ms au lieu de ~15 ms. **× 35** avant même de toucher au modèle.

## Pourquoi ONNX, et pas juste le booster

Le booster LightGBM natif (`booster_.predict` sur numpy) descend déjà à 0,137 ms par prédiction — × 23 vs sklearn. La conversion ONNX (via `onnxmltools`, servie par `onnxruntime.InferenceSession` en `CPUExecutionProvider`) va encore plus loin : **0,0156 ms** en médiane sur prédiction unitaire, soit **× 201** vs la référence sklearn, et 8,8× le booster. Bonus concrets en production :

- l'artefact passe de 8,3 Mo à **5,6 Mo** (− 32 %) ;
- plus besoin de LightGBM dans l'image Docker — une seule dépendance `onnxruntime`, thread-safe, sans GIL pendant le calcul natif ;
- `intra_op_num_threads = 1` : sur requête unitaire, le multithreading nuit (mesuré : ~1,6× plus lent), et le runtime est déjà le plus rapide mono-thread.

Détail mesuré qui compte pour le cas d'usage : le coût fixe de la couche sklearn (~2,6 ms par appel) ne s'amortit qu'en batch. Pour du scoring **unitaire en ligne** — précisément ce que fait l'API — ONNX est imbattable.

## La parité se prouve, elle ne se décrète pas

Convertir un modèle, c'est facile. Garantir qu'il décide pareil, c'est le travail. Le protocole, automatisé dans les tests :

1. **Écart maximal des probabilités** entre ONNX et `predict_proba` sklearn sur 1000 lignes : 2,3 × 10⁻⁷ (tolérance fixée à 10⁻⁴). L'écart vient du float32 vs float64.
2. **Décisions divergentes** au seuil métier 0,45 (coût FN = 10 × FP) : **0 sur 1000**. C'est la seule métrique qui compte — la décision de crédit, pas la probabilité brute.
3. Le test tourne en **CI à chaque push** : toute reconversion du modèle casse le build si la parité dérive.

## Le repli qui rend le système serein

Au démarrage, l'API tente de charger `model.onnx`. Fichier absent, illisible, sortie de probabilités introuvable ? Repli transparent sur le modèle skops avec `booster_.predict(num_threads=1)` — dont les probabilités sont *bit à bit identiques* à sklearn (mesuré). L'endpoint `GET /info` expose le moteur actif (`onnx` ou `lightgbm_sklearn`) : le repli est visible, jamais silencieux.

## Ce que ça change concrètement

Chaque réponse `/predict` embarque son `inference_ms`, loggé en SQLite : la latence devient une donnée de monitoring, suivie sur le dashboard Streamlit (p95 dans le temps). Et l'image Docker `python:3.12-slim` n'embarque que l'essentiel — l'inférence n'est plus la partie fragile du service.

L'enseignement transférable : **profilez avant d'optimiser**. J'aurais pu passer une semaine à tuner LightGBM alors que le temps se perdait dans pandas. Le rapport complet (médianes, p95, effet du batch et du parallélisme) est rejouable via `optimization/profile_inference.py` — parce qu'un chiffre qu'on ne peut pas reproduire n'est pas une métrique, c'est une anecdote.
