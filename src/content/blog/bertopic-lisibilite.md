---
title: 'Faire parler BERTopic : MMR, filtres grammaticaux et seuils de confiance'
description: >-
  Le vrai problème du topic modeling n'est pas de trouver des topics, mais de
  les rendre lisibles : trois leviers concrets testés sur des commentaires YouTube.
pubDate: 2026-12-30
tags:
  - nlp
  - bertopic
  - topic-modeling
  - fastapi
---

Entraîner un modèle de topic modeling, c'est dix lignes de BERTopic. Obtenir des topics qu'un humain peut **nommer et utiliser**, c'est une autre histoire. Sur mon projet d'analyse de commentaires YouTube, le pipeline standard (embeddings → UMAP → HDBSCAN → c-TF-IDF) sortait des étiquettes comme « video, super, merci, vraiment » — techniquement correctes, humainement inutiles. Voici les trois leviers qui ont changé la donne.

## Le socle : des embeddings qui parlent la langue des données

Tout part de la représentation vectorielle des commentaires. Les vidéos scrapées étant majoritairement francophones, j'utilise `paraphrase-multilingual-MiniLM-L12-v2` : un compromis mesuré entre qualité sémantique et coût CPU (le scraping et l'entraînement tournent sans GPU). Ensuite, UMAP réduit la dimension, HDBSCAN découvre les clusters sans imposer leur nombre à l'avance — avec `min_topic_size=15` et `max_topics=50` pour cadrer la granularité.

Jusque-là, c'est le tutoriel officiel. Le problème commence à l'étape suivante : la **représentation** des topics, ces listes de mots censées les décrire.

## Levier 1 — MMR : de la diversité dans les mots-clés

Par défaut, c-TF-IDF classe les mots par pertinence — et les dix premiers sont souvent des quasi-synonymes du même terme dominant. **Maximal Marginal Relevance** corrige ça : chaque mot retenu doit être à la fois proche du topic *et* éloigné des mots déjà choisis. Le paramètre `diversity=0.3` dose l'arbitrage.

Résultat : au lieu de « video, vidéo, videos, ta video », on obtient des listes qui couvrent les facettes réelles du sujet — montage, rendu, logiciel, export. C'est la différence entre un topic qu'on devine et un topic qu'on nomme en trois secondes.

## Levier 2 — le filtrage grammatical (Part-of-Speech)

Le français des commentaires YouTube est bruité : interjections, politesses, conjugaisons. Le filtrage **Part-of-Speech** (`use_pos_filtering=True`) ne conserve que les patterns grammaticaux porteurs de sens — typiquement noms et adjectifs — et éjecte les verbes d'usage et mots vides que la stoplist standard rate.

Concrètement, « merci pour cette super video vraiment top » disparaît des représentations, et les topics gagnent en substance : des noms d'objets, de technologies, de problèmes. C'est le levier au meilleur rapport effort/effet : un booléen de config, une lisibilité immédiatement meilleure.

## Levier 3 — un seuil de confiance sur la prédiction

Troisième problème, en aval : prédire la thématique d'un **nouveau** commentaire. HDBSCAN attribue des probabilités d'appartenance ; sans garde-fou, « lol » se voit assigner un topic avec 12 % de confiance et l'utilisateur croit le résultat.

La réponse est un **seuil de confiance** explicite (`confidence_threshold=0.2`) : en dessous, l'API répond franchement « indéterminé » plutôt que de classer au hasard. En analyse exploratoire, un faux topic est pire qu'un refus de prédire — il fausse silencieusement les statistiques du dashboard. Le seuil est configurable par variable d'environnement, parce que le bon arbitrage dépend du corpus, pas d'une vérité universelle.

## Ce que ça donne assemblé

Ces trois leviers se combinent dans la config et se règlent indépendamment :

| Levier | Paramètre | Défaut | Effet |
|---|---|---|---|
| Diversité des mots-clés | `MMR_DIVERSITY` | 0,3 | topics nommables |
| Filtrage grammatical | `USE_POS_FILTERING` | True | mots porteurs de sens |
| Garde-fou prédictif | `CONFIDENCE_THRESHOLD` | 0,2 | zéro classification forcée |

L'ensemble est exposé via une API FastAPI (entraînement en arrière-plan, prédiction en direct) avec visualisations Plotly — et un mode démo hors-ligne, YouTube bloquant quasi systématiquement le scraping depuis les IP de datacenter.

L'enseignement transférable : en NLP non supervisée, **la métrique qui compte est humaine**. Aucun score de cohérence ne remplace le test « quelqu'un peut-il nommer ce topic en trois secondes ? ». MMR, PoS et seuils de confiance ne rendent pas le modèle plus intelligent — ils rendent ses sorties actionnables.
