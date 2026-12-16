---
layout: page
lang: fr
title: "07. Diagrammes de classes : trois usages en conception"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113702im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgClassDiagrams/1.PNG)

[Chapitre original archivé](https://web.archive.org/web/20250826113701/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ClassDiagrams.html) · [Illustrations](illustrations.html)

Ces exemples sont indépendants du rejeu principal. Le modèle mécanique ToyCatapult n'a pas besoin d'un modèle de données pour l'exercice. Si vous reproduisez ces dessins, faites-le dans une copie : les classes et associations créées se retrouvent dans le dossier **Data** du niveau concerné. Dans l'un des onglets du Workflow, allez à **Transverse Modeling → [CDB] Create a new Class Diagram**. L'essentiel utilise **Class**, **Association** et **Generalization** de la palette.

## Contexte : rendre les interfaces visibles

Dans `[CDB] Operational Context`, dessinez une classe `Toy-Catapult-Concept` au centre et les parties prenantes ou entités de contexte autour. Utilisez **Class** pour les nœuds, **Association** pour les liens, en style rectiligne. Par exemple, reliez `Parent` à `Toy-Catapult-Concept` et, dans **Properties**, saisissez `stores` sur le rôle de l'association qui doit apparaître auprès de la cible. L'association peut conserver son nom généré, `DataAssociation34` dans l'exemple. Si rien ne s'affiche au bon endroit, vérifiez les deux rôles et le sens des extrémités. Contrôlez aussi que la lecture de la vue permet de comprendre que l'enfant prend le jouet dans l'espace de rangement et s'en sert.

## Classification : garder la trace des alternatives

Dans `[CDB] Context Classification`, représentez chaque alternative avec **Class** et structurez l'arbre avec **Generalization**. Utilisez des lignes rectilignes et, au besoin, des **Note** placées derrière les nœuds pour signaler un groupe de choix. L'exemple mène au concept de trébuchet ; conservez aussi les branches non retenues afin de pouvoir revenir à un choix antérieur si l'option retenue se révèle inadaptée.

## Influence : relier l'intervention à ses effets

1. Dans `[CDB] Influence Diagram`, placez `Entertainment-Pleasure` et reliez-y les influences `Narrative`, `Humour`, `Challenge`, `Anticipation` et `Sensory Stimulation`. Ajoutez des influences intermédiaires, par exemple `Personality` vers `Narrative`. Utilisez les associations et leurs rôles comme pour le contexte, avec des lignes obliques. Cette première vue décrit la situation existante.
2. Clonez cette vue pour obtenir `[CDB] Value Proposition`. Ajoutez `Toy-Catapult-Concept` et montrez par quels effets il peut contribuer au plaisir : histoire de bataille, personnalité donnée au jouet, précision du tir comme défi, attente avant le déclenchement, sensations tactiles des matériaux et apport visuel des formes ou des couleurs. Le diagramme décrit des hypothèses sur la valeur apportée, pas une mesure de cette valeur.

[Études de cas](08-etudes-de-cas.html)
