---
layout: page
lang: fr
title: "05. Architecture physique : lire un exemple complet"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113658im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgPhysicalArchitecture/1.PNG)

[Chapitre original archivé](https://web.archive.org/web/20250826113657/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/PhysicalArchitecture.html) · [Illustrations](illustrations.html)

Le parcours Catapult s'arrête à la **Logical Architecture**. N'ajoutez ni composants physiques ni allocations matérielles au modèle de ce tutoriel. Pour voir la suite de la méthode, ouvrez le projet d'exemple **In-Flight Entertainment System** fourni dans le répertoire `samples` de la distribution Capella citée par les auteurs. Si votre distribution ne le contient pas, les deux figures référencées dans la galerie permettent de faire la lecture ci-dessous.

## Lire les deux vues

1. Ouvrez la représentation d'architecture physique générale d'IFE. Repérez la frontière du système, les acteurs, les composants physiques, leurs fonctions allouées et les échanges. Comparez au LAB de Catapult : les symboles peuvent se ressembler, mais ici il s'agit de décisions de réalisation et de déploiement.
2. Recherchez la chaîne fonctionnelle `Start Playing VOD Movie` et ouvrez sa vue ciblée. Suivez les éléments qui contribuent à la chaîne ; comparez les éléments masqués dans cette vue au périmètre plus large de la vue générale. La réduction de l'affichage sert à expliquer le comportement, sans supprimer ces autres éléments du modèle.
3. Sur un autre projet, partez d'un **Physical Component Breakdown** pour décomposer les composants physiques, d'un **Physical Data Flow** pour travailler leurs échanges et interfaces, et, lorsque les choix de réalisation l'exigent, d'un **Physical Function Breakdown** pour raffiner les fonctions. Séparez les vues internes à un composant des vues reliant les composants entre eux lorsqu'un dessin unique devient illisible.

**Résultat attendu :** savoir distinguer une responsabilité logique d'un choix d'implantation (logiciel, matériel, déploiement, interface), et passer d'une vue d'ensemble à une vue construite pour une question précise.

[Génération et partage](06-generation-et-partage.html)
