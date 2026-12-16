---
layout: page
lang: fr
title: "04. Architecture logique : ouvrir la boîte noire"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

![Exemple de la représentation dans le rejeu Capella](images/41-la-lcbd-quatre-composants.jpg)

*Illustration : capture du rejeu de Cédric Brun, sur une version plus récente de Capella.*

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113652im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgLogicalArchitecture/6.PNG)

![Machine à états du rejeu](images/52-la-msm-verifie.jpg)

[Chapitre original archivé](https://web.archive.org/web/20250826113652/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/LogicalArchitecture.html) · [Illustrations](illustrations.html) · [Étape précédente](03-analyse-systeme.html)

Dans la SA, le système apparaît comme un bloc vu de l'extérieur. En LA, répartissez ses responsabilités entre des composants, puis vérifiez que leurs échanges permettent les deux usages étudiés. À ce stade, le modèle ne fixe pas encore les pièces ni les technologies.

## Choisir les responsabilités

Plusieurs découpages sont possibles : rapprocher des éléments fortement couplés, partir des fonctions importantes, ou organiser le travail suivant les compétences des équipes. L'exemple répartit les fonctions issues de `Arm`, `Load`, `Fire` et `Launch` entre quatre composants :

| Composant | Responsabilité |
|---|---|
| `Energy Storage` | Mettre de l'énergie en réserve, puis la libérer. |
| `Projectile Containment` | Garder le projectile en place jusqu'au départ. |
| `Lock and Release` | Prendre en charge l'armement et les commandes de libération. |
| `Launch` | Transmettre l'énergie au projectile et le lancer. |

## Transférer les éléments SA

1. Dans l'onglet **Logical Architecture** de l'Activity Explorer, lancez **Perform an automated transition of System Actors**, puis **Apply** et confirmez. Sous **ToyCatapult.aird → ToyCatapult → Logical Architecture → Structure**, recherchez `Child`, `Parent`, `Projectile` et `Toy Train`. Les transitions peuvent aussi amener les fonctions, échanges et allocations déjà définis. Par exemple, sélectionnez `Escape catapult` sous **Logical Functions → Root Logical Function**. Dans **Semantic Browser**, vérifiez son allocation à `Pet gerbil` et la réalisation de sa fonction système.
2. Sous `Arm` côté LA, cherchez `Detect energy limit` ; sous `Launch`, cherchez `Transfer energy to projectile`. Si une de ces fonctions manque, ouvrez son équivalent sous **System Analysis → System Functions → Root System Function**, puis **Transitions → Functional Transition → Apply**. Revérifiez côté LA avant de poursuivre ; inutile de recréer manuellement des doublons.
3. Lancez **Perform an automated transition of System Analysis Capabilities** et contrôlez le dossier **Logical Architecture → Capabilities**. Les capacités logiques servent de conteneur aux scénarios.

## Dessiner la structure et les couloirs de Child Plays

1. Depuis le Workflow LA, créez un **[LCBD] Logical Component Breakdown**. Masquez les acteurs ajoutés d'office sans les supprimer du modèle. Avec **Logical Component**, créez les quatre composants comme enfants de `Logical System` et enregistrez.
2. Créez un **Logical Architecture Blank** et nommez la vue `[LAB] Logical Architecture View of Child Plays Scenario`. L'intitulé de l'action dans le Workflow peut prêter à confusion : la représentation attendue est bien un LAB, pas le LCBD de l'étape précédente. Avec **Actors** et **Components**, affichez `Child`, `Projectile`, `Logical System` et ses quatre composants. Élargissez les blocs de façon à rendre lisibles les fonctions et leurs ports.
3. Avec **Manage Functional Allocation**, répartissez les fonctions suivantes. Avec **Allocated Functions**, affichez les fonctions déjà allouées aux acteurs sans créer de nouvelles fonctions.

| Bloc | Fonctions à montrer ou allouer |
|---|---|
| `Energy Storage` | `Store energy` |
| `Lock and Release` | `Detect energy limit`, `Arm system`, `Detect release command from child` |
| `Projectile Containment` | `Hold projectile`, `Limit size of projectiles accepted` (cette dernière sera masquée dans la vue Child Plays) |
| `Launch` | `Transfer energy to projectile`, `Launch projectile` |
| `Child` | `Apply energy to toy`, `Stop applying energy to toy`, `Load projectile`, `Issue release command` |
| `Projectile` | Toutes les fonctions disponibles pour cet acteur |

4. Ajoutez un **Split** dans `Energy Storage` (nom généré `Split 20` dans le modèle fourni). Déplacez le port de sortie de l'échange existant `Stored energy level` de `Store energy` vers `Split`, en gardant la cible `Detect energy limit`. Créez `Abandon toy prematurely` dans `Child` et `Release energy` dans `Energy Storage` avec **Logical Function**.
5. Avec **Functional Exchange**, complétez la dérivation :

| Source | Échange | Cible |
|---|---|---|
| `Store energy` | `Stored energy level` | `Split` |
| `Split` | `System partially armed` | `Abandon toy prematurely` |
| `Abandon toy prematurely` | `System partially armed and abandoned` | `Release energy` |

6. Retirez `Limit size of projectiles accepted` avec **Delete From Diagram**, sans supprimer l'élément du modèle. Contrôlez que le chemin normal passe toujours par `Detect energy limit` et qu'un abandon peut rejoindre `Release energy` avant tout tir.

## Faire la variante Parent Teaches

Dans **Representations per Category → Logical Architecture → Logical Architecture Blank**, appliquez **Clone Diagram** à la vue Child Plays puis **Rename** vers `[LAB] Logical Architecture View of Parent Teaches Scenario`. Dans le clone uniquement :

1. Retirez avec **Delete From Diagram** les fonctions `Issue release command` de Child et `Detect release command from child`.
2. Affichez `Parent` et `Toy train` avec **Actors**. Placez `Child` et `Parent` à gauche du système, `Projectile` et `Toy train` à droite.
3. Vérifiez avec **Manage Functional Allocation** que `Detect release command from toy train` est allouée à `Lock and Release`. Avec **Allocated Functions**, affichez-la dans ce bloc, ajoutez `Position catapult beside toy train track` et `Start toy train` chez Parent, puis `Travel around track` et `Issue release command` chez Toy train. La fonction de même nom chez Child doit rester dans le modèle, mais pas dans la vue.

## Construire les chaînes

Dans la vue Child Plays, sélectionnez le chemin continu d'échanges de `Apply energy to toy` à `Fly and land`, incluant la portion avec Split. Sur la sélection, utilisez **Functional Chain → Create a Functional Chain** ; nommez-la `Single Shot Functional Chain`. Répétez dans Parent Teaches pour `Train Shot Functional Chain`. Si l'entrée de menu n'est pas proposée, vérifiez la continuité et la sélection des échanges, et non les seuls blocs.

Les liaisons ci-dessous ont été relevées dans le modèle Capella 6.0 joint. Suivez d'abord le tronc commun, puis un déclenchement, puis la fin commune. Il s'agit de la chaîne de tir nominal ; la branche d'abandon est contrôlée séparément.

| Source | Échange | Cible |
|---|---|---|
| `Apply energy to toy` | `Energy from child` | `Store energy` |
| `Store energy` | `Stored energy level` | `Split 20` |
| `Split 20` | `Stored energy level` | `Detect energy limit` |
| `Detect energy limit` | `Energy limit reached` | `Arm system` |
| `Arm system` | `System armed` | `Stop applying energy to toy` |
| `Stop applying energy to toy` | `System armed but unloaded` | `Load projectile` |

| Branche | Source | Échange | Cible |
|---|---|---|---|
| Child | `Load projectile` | `System armed and loaded` | `Issue release command` (Child) |
| Child | `Issue release command` (Child) | `Release command` | `Detect release command from child` |
| Train | `Load projectile` | `System armed and loaded` | `Position catapult beside toy train track` |
| Train | `Position catapult beside toy train track` | `Catapult in position` | `Start toy train` |
| Train | `Start toy train` | `Start train command` | `Travel around track` |
| Train | `Travel around track` | `Catapult encountered beside track` | `Issue release command` (Toy train) |
| Train | `Issue release command` (Toy train) | `Release command from toy train` | `Detect release command from toy train` |

| Source | Échange | Cible |
|---|---|---|
| `Detect release command from child` ou `Detect release command from toy train` (suivant la branche) | `Catapult disarmed` | `Transfer energy to projectile` |
| `Transfer energy to projectile` | `Energy transfer complete` | `Launch projectile` |
| `Launch projectile` | `Energy transferred` | `Fly and land` |

## Définir les états du système

Depuis l'onglet LA, lancez **[MSM] Create a new Mode State Machine diagram**, sélectionnez `Logical System` et ouvrez `[MSM] Default Region`. Avec **Initial**, placez le pseudo-état `Initial` ; avec **State**, créez les cinq états de la table. Dessinez chaque arc avec **Transition**, de la source vers la cible. Dans les propriétés de l'arc, ouvrez **Triggers → …** et liez l'échange ou la fonction du modèle : le simple renommage de l'arc ne crée pas ce lien.

| De | À | Déclencheur |
|---|---|---|
| `Initial` | `Unloaded, stable, unarmed` | Aucun |
| `Unloaded, stable, unarmed` | `Unloaded, unstable, unarmed` | `Energy from child` |
| `Unloaded, unstable, unarmed` | `Unloaded, stable, unarmed` | `System partially armed and abandoned` |
| `Unloaded, unstable, unarmed` | `Unloaded, armed` | `Arm system` |
| `Unloaded, armed` | `Loaded, armed` | `Projectile in system` |
| `Loaded, armed` | `Loaded, unstable, unarmed` | `Catapult disarmed` |
| `Loaded, unstable, unarmed` | `Unloaded, stable, unarmed` | `Energy transferred` |

La boucle courte traduit une tentative abandonnée qui revient à l'état stable. En option, sélectionnez `Unloaded, stable, unarmed` et associez-lui `Store energy` dans **Operational Activities / Functions → …** pour illustrer la disponibilité d'une fonction dans un état.

## Scénario optionnel : l'abandon avant armement

1. Créez un **[ES] Exchange Scenario**, attaché à la capacité de sûreté `Provide Safety` (graphie du modèle de référence ; elle varie dans le texte source). Nommez-le `[ES] Child Abandons Toy Prematurely Scenario`.
2. Placez `Child` à gauche (**Actors**), `Energy Storage` au centre et `Logical System` à droite (**Components**).
3. Avec **Allocated Function**, placez les fragments `Retrieve toy from storage`, `Apply energy to toy` et `Abandon toy prematurely` sur Child, puis `Store energy`, `Split 20` et `Release energy` sur Energy Storage. Reliez les fragments à l'aide de **Functional Exchange** et des échanges déjà présents ; la séquence du modèle joint est :

| Échange | De | Vers |
|---|---|---|
| `Toy catapult in play area` | `Retrieve toy from storage` | `Apply energy to toy` (même ligne de vie) |
| `Energy from child` | `Apply energy to toy` | `Store energy` |
| `Stored energy level` | `Store energy` | `Split 20` |
| `System partially armed` | `Split 20` | `Abandon toy prematurely` |
| `System partially armed and abandoned` | `Abandon toy prematurely` | `Release energy` |

4. Avec **Involved State / Mode**, marquez sur la ligne de vie Logical System les états successifs `Unloaded, stable, unarmed`, `Unloaded, unstable, unarmed` puis `Unloaded, stable, unarmed`. Contrôlez qu'aucun projectile n'est lancé dans ce scénario.

## Finaliser la vue d'ensemble

Clonez le LAB Parent Teaches pour produire `[LAB] Logical Architecture Final`. Réaffichez les fonctions utiles masquées dans les vues de scénario, agencez composants, acteurs et ports. Faites deux clones, `[LAB] Logical Architecture Single Shot Chain` et `[LAB] Logical Architecture Train Shot Chain`, et affichez dans chacun sa chaîne avec **Functional Chains**. Vérifiez les deux déclenchements, la présence du retour à l'état stable et la distinction entre éléments cachés et réellement supprimés.

[Architecture physique dans l'exemple IFE](05-architecture-physique.html)
