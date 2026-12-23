---
title: J'ai refait mon portfolio — et pourquoi vous devriez regarder le vôtre
description: >-
  Du HTML statique en un seul fichier à un site Astro avec blog : ce que la
  refonte change vraiment pour un recruteur, et combien ça coûte (presque rien).
pubDate: 2026-12-23
tags:
  - portfolio
  - astro
  - carrière
---

Mon portfolio tenait dans un seul `index.html`. Il était soigné visuellement, mais il ne racontait rien : trois cartes de compétences et un flux GitHub brut, alors que mes dépôts contenaient des projets avec des métriques, des benchmarks et des démos.

## Le vrai problème n'était pas technique

Un portfolio n'est pas un problème de stack. C'est un problème de **récit** : un recruteur doit comprendre en moins de deux minutes quel problème vous avez résolu, avec quels moyens, et avec quels résultats mesurés.

Mes règles désormais, valables pour chaque projet phare :

1. **Un problème réel** raconté en deux lignes — pas « j'ai utilisé BERT », mais « découvrir les thématiques de 10 000 commentaires sans les lire ».
2. **Des preuves chiffrées** : AUC, latence, coût métier, temps d'inférence.
3. **Une démo qui tourne** : un lien live vaut dix captures d'écran.
4. **Un lancement en une commande** : Docker ou script, pas quinze étapes.

## Le choix d'Astro

Le site reste statique — gratuitement hébergé sur GitHub Pages — mais généré par [Astro](https://astro.build) :

- les projets et articles vivent en Markdown avec schémas validés (content collections) ;
- le site n'embarque quasi aucun JavaScript : rapide, sobre, bon en SEO ;
- le blog est intégré, et chaque article devient un post LinkedIn.

## Le coût, ligne par ligne

| Poste | Coût |
|---|---|
| Hébergement (GitHub Pages) | 0 € |
| Astro, blog, génération | 0 € |
| Domaine personnalisé (optionnel mais recommandé) | ~12 €/an |

Moins de 15 € par an pour un site rapide, mesurable et évolutif. L'investissement réel est le temps de rédaction — et c'est précisément ce qui fait la valeur.
