---
layout: page
lang: fr
title: "Tutoriel Capella 6.0 : ToyCatapult"
share: false
---

Un grand-parent lance le projet : concevoir un jouet avec lequel un enfant et son parent pourront jouer ensemble. La catapulte est l'exemple qui permet de suivre le raisonnement Arcadia, depuis le jeu vu par les participants jusqu'à la décomposition interne du système.

Cette adaptation en français suit le tutoriel *Engineering Systems Architecture*, version du 15 avril 2023, d'Uğur Arıkan et Peter Jackson (Singapore University of Technology and Design). Elle a été rédigée à partir des [pages originales archivées](https://web.archive.org/web/20250612104103/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/index.html). Les libellés de Capella et du modèle restent en anglais. Le site distinguait les étapes qui font avancer le projet des exercices de prise en main : on peut omettre ces derniers lors d'un premier passage.

| Partie | Résultat visé |
|---|---|
| [01. Démarrage](01-demarrage.html) | Un projet vide nommé ToyCatapult, avec l'Activity Explorer ouvert. |
| [02. Analyse opérationnelle](02-analyse-operationnelle.html) | Acteurs, activités et scénarios du jeu, sans définir l'intérieur du système. |
| [03. Analyse système](03-analyse-systeme.html) | Missions, fonctions, échanges et comportement vus à la frontière du système. |
| [04. Architecture logique](04-architecture-logique.html) | Composants logiques, allocations, échanges et comportement interne. |
| [05. Architecture physique](05-architecture-physique.html) | Observer un exemple distinct ; le ToyCatapult des auteurs s'arrête à la LA. |
| [06. Génération et partage](06-generation-et-partage.html) | Exporter des vues et ouvrir le projet des auteurs. |
| [07. Diagrammes de classes](07-diagrammes-de-classes.html) | Modéliser des catégories et les relations entre concepts. |
| [08. Études de cas](08-etudes-de-cas.html) | Continuer sur les exemples publiés par les auteurs. |

- [Illustrations et captures](illustrations.html) : les captures du rejeu sont distinguées des images historiques consultables dans la Wayback Machine.
- [Projet original des auteurs](https://web.archive.org/web/20250829154459id_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/Downloads/ToyCatapultExport.zip) : modèle Capella 6.0, sans installateur. Le SHA-256 est `5e7c57cc62da6be1f8de362f6fc76e45488b5e6ba1542617dd2473fba1b328a0` ; le téléchargement pointe vers la Wayback Machine et a été vérifié.

Pour apprendre, créer un projet vide. Pour examiner le résultat ou migrer le modèle, importer une **copie** du ZIP dans un espace de travail distinct.

[Inventaire du projet original](modeles/inventaire-reference.html) : les 30 représentations ainsi que les fonctions et leurs échanges, extraits du ZIP vérifié. S'en servir pour comparer un résultat, sans supposer que le modèle final reprend à l'identique toutes les données d'une capture intermédiaire.
