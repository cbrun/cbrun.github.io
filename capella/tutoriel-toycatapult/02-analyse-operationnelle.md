---
layout: page
lang: fr
title: "02. Analyse opérationnelle"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

![Exemple de la représentation dans le rejeu Capella](images/06-oes-jeu.jpg)

*Illustration : capture du rejeu de Cédric Brun, sur une version plus récente de Capella.*

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113630im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgOperationalAnalysis/31.PNG)

[Chapitre d’origine archivé](https://web.archive.org/web/20250826113623/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/OperationalAnalysis.html) · [Illustrations](illustrations.html)

**Objectif.** Décrire comment un enfant et son parent jouent ensemble, sans décider à ce stade de la conception du jouet. À la fin, le modèle doit relier deux scénarios à une capacité opérationnelle et rendre explicites les activités, leurs responsables et leurs échanges.

## 1. Acteurs et entités

Ouvrir l’**Activity Explorer**, puis l’onglet **Operational Analysis**. Créer un **Operational Entity Breakdown** et l’appeler `[OEBD] Operational Entities`. Avec **Operational Actor**, déposer deux acteurs et les renommer `Parent` et `Child` (F2 ou champ **Name** dans **Properties**).

Le chapitre présente `Toy` et `Toy Train` comme exercice de découverte de la palette. Fais-le si tu poursuis vers l’analyse système : la suite les réutilise et le ZIP de référence les contient. Créer les deux avec **Operational Entity**, puis appliquer **Contained In** de `Toy Train` vers `Toy`. Vérifier dans l’explorateur que le train est imbriqué sous le jouet générique, tandis que `Parent` et `Child` restent des acteurs du contexte.

**Bon réflexe.** Ajouter un objet depuis l’outil de création d’un diagramme l’ajoute au modèle et peut le faire apparaître dans d’autres représentations. Avant une suppression, distinguer **Delete from Model** (efface l’objet et les relations dépendantes) de **Delete from Diagram** et **Hide element** (agissent sur la vue). Pour essayer la suppression du modèle, utiliser une copie de travail ou recréer immédiatement l’acteur avant de continuer. Enregistrer avec Ctrl+S. Les diagrammes s’ouvrent aussi depuis **Representations per category → Operational Analysis**.

## 2. Capacité et acteurs impliqués

1. Créer `[OCB] Operational Capabilities`. Avec **Operational Capability**, créer `Entertain Child and Parent`. Le résultat attendu est une occasion de jouer ensemble adaptée à un enfant de quatre ans, sans danger.
2. Insérer les acteurs existants `Child` et `Parent` avec **Operational Actors** et le dialogue de transfert. L’outil pluriel réutilise les objets ; **Operational Actor**, au singulier, en crée un nouveau.
3. Avec **Involvement**, relier la capacité à chacun des deux acteurs, en choisissant la capacité puis l’acteur. Contrôler qu’il existe deux liens et toujours seulement deux acteurs humains dans le modèle.
4. Si nécessaire, retirer puis réinsérer `Child` dans cette vue pour vérifier la différence entre retirer une représentation et supprimer l’acteur. Cette manipulation ne doit pas ôter ses implications de la version finale.

## 3. Activités et parcours, par responsable

Créer le diagramme **Operational Architecture** `Activities for Child Plays Scenario`. Insérer les deux acteurs avec **Operational Actors**. Agrandir leurs cadres pour en faire deux couloirs verticaux. Déposer les activités **dans** les cadres pour créer l’allocation en même temps que l’activité.

- **Child** : `Retrieve toy from storage` et `Play with toy`.
- **Parent** : `Return toy to storage`.

Avec **Interaction**, cliquer source puis cible. Pour la lecture, utiliser **Rectilinear Style Routing** et placer les activités dans l’ordre du scénario.

- `Retrieve toy from storage` → `Play with toy` : `Toy moved to play area`.
- `Play with toy` → `Return toy to storage` : `Toy abandoned in play area`.

Dans l’explorateur, utiliser **Clone Diagram** sur cette représentation et nommer la copie `Activities for Parent Teaches Scenario`. Le clone ne doit pas créer de nouveaux acteurs ni les trois activités déjà saisies. Ajouter `Demonstrate novel use of toy` dans le bloc `Parent`. Masquer `Toy moved to play area` sur ce clone seulement. Compléter les échanges :

- `Retrieve toy from storage` → `Demonstrate novel use of toy` : `Toy transferred to parent`.
- `Demonstrate novel use of toy` → `Play with toy` : `Toy transferred to child`.
- Réutiliser `Toy abandoned in play area` pour terminer le second parcours.

## 4. Scénarios d’entités opérationnelles

Les couloirs des vues d’architecture aident à raconter le parcours ; c’est le scénario d’entités qui rend son déroulement explicite et le rattache à sa capacité.

1. Dans l’Activity Explorer, choisir **Create a new Operational Entity Scenario**, sélectionner `Entertain Child and Parent`, puis nommer la représentation `[OES] Child Plays with Toy`.
2. Insérer `Child` et `Parent` via **Operational Entities / roles**. L’enfant commence le scénario : placer sa ligne de vie à gauche.
3. Avec **Activity**, poser deux fragments sur la ligne de l’enfant, `Retrieve toy from storage` puis `Play with toy`, et `Return toy to storage` sur celle du parent.
4. Avec **Interaction**, sélectionner les positions sur les lignes de vie qui bornent le message. Pour `Toy moved to play area`, cliquer deux fois sur la ligne de `Child` entre les deux activités. Pour `Toy abandoned in play area`, partir de `Child` et rejoindre `Parent`. Dans le dialogue, vérifier les activités source et cible et sélectionner l’échange déjà présent si proposé. Ne conserver qu’un échange de chaque couple source/cible dans le modèle.
5. Ajuster les hauteurs pour associer les fragments à leurs messages ; l’ordre se lit de haut en bas. Un double clic sur l’onglet maximise la zone d’édition, puis la rétablit.

Créer de la même façon `[OES] Parent Teaches Child`, toujours sous `Entertain Child and Parent`. Les fragments sont, dans l’ordre : récupération par l’enfant, démonstration par le parent, jeu par l’enfant et rangement par le parent. Intercaler `Toy transferred to parent`, `Toy transferred to child` puis `Toy abandoned in play area`. Contrôler les directions enfant → parent → enfant → parent.

## 5. Vue des interactions et processus partagé

1. Créer `[OAIB] Root Operational Activity` et insérer les quatre activités avec **Operational Activities**. Les interactions existantes doivent apparaître avec leurs extrémités. **Arrange Selection** fournit un point de départ pour le placement.
2. Sélectionner la liaison `Toy abandoned in play area`, puis **Operational Process → Create an Operational Process** dans le menu contextuel. Renommer `Play process`. Elle relie `Play with toy` à `Return toy to storage` et appartient aux deux scénarios. Vérifier la mise en évidence des activités et la présence du processus sous la racine des activités.
3. Dans cet exercice, le processus est une portion de parcours sans cycle et avec une fin. Ne pas sélectionner les deux branches alternatives pour fabriquer artificiellement un parcours linéaire.

## 6. Vue d’ensemble

Cloner `Activities for Parent Teaches Scenario` sous le nom `[OAB] Operational Architecture`. Reserrer la disposition sans déplacer les activités d’un acteur à l’autre. Via **Show/Hide** sur le fond du diagramme, rendre à nouveau visible `Toy moved to play area`. Avec **Operational Processes**, afficher `Play process`.

**Contrôle avant l’analyse système :** 2 acteurs humains ; 2 entités supplémentaires si tu poursuis le cas du train ; 4 activités, toutes allouées ; 4 interactions (le rangement est partagé) ; 2 scénarios sous la même capacité ; 1 processus. La vue d’ensemble doit montrer les quatre échanges et les deux allocations humaines. Enregistrer avant les transitions du [chapitre suivant](03-analyse-systeme.html).
