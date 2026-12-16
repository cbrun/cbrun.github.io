---
layout: page
lang: fr
title: "03. Analyse système"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

![Exemple de la représentation dans le rejeu Capella](images/34-sdfb-deux-chaines.jpg)

*Illustration : capture du rejeu de Cédric Brun, sur une version plus récente de Capella.*

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113711im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgSystemAnalysis/68.PNG)

[Chapitre d’origine archivé](https://web.archive.org/web/20250826113704/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/SystemAnalysis.html) · [Illustrations](illustrations.html) · [Retour à l’analyse opérationnelle](02-analyse-operationnelle.html)

**Objectif.** Poser la frontière du jouet étudié, ses interfaces et son comportement observable. La conception des mécanismes est laissée hors de cette étape. Les libellés de saisie ci-dessous suivent le projet v6.0 fourni par les auteurs ; la prose du site comporte des variantes de casse et parfois des libellés intervertis. Les séries d’échanges ont été recoupées avec le modèle.

## 1. Frontière et traçabilité

1. Dans l’onglet **System Analysis** de l’Activity Explorer, lancer **Contextually create new System Actors from Operational Entities/Actors**. Sélectionner les quatre éléments de l’analyse opérationnelle et **Apply**. Cette transition crée les acteurs système `Child`, `Parent`, `Toy`, `Toy Train` ainsi que les fonctions des activités déjà allouées.
2. Sélectionner `Parent` dans le **Semantic Browser** : relever le lien de réalisation vers `Parent` en OA et les fonctions allouées `Demonstrate novel use of toy` et `Return toy to storage`. **Select in Project Explorer** permet de vérifier où la fonction a été créée.
3. Créer `[CSA] System Context`. L’objet `System` est le système d’intérêt : il représente ici le jouet. Créer un acteur externe `Projectile`. Appliquer **Actor Generalization** de `Toy Train` vers `Toy`, et de `Projectile` vers `Toy`. Le projectile est hors de la frontière, même si sa participation est nécessaire aux scénarios. Vérifier visuellement le sens des deux généralisations.

## 2. Mission et capacités

Utiliser la transition **Contextually create new System Capability or Mission from Operational Capability**, choisir **System Mission**, sélectionner `Entertain Child and Parent`, puis **Apply**. Dans le résumé de la mission, écrire le but de jeu partagé, plaisant pour le parent et son enfant de quatre ans, avec une contrainte de sécurité. Dans le Semantic Browser, vérifier le lien vers la capacité OA d’origine.

- Créer `[MB] Missions` avec **Create a new Mission and / or Capability Blank diagram**. Ajouter la mission avec **Missions**, `Child` et `Parent` avec **Actors**, puis deux **Actor Involvement** de la mission vers les acteurs.
- Créer `[MCB] Capabilities`. Insérer la mission existante puis créer `Entertain Child`, `Engage Parent`, `Provide Safety` avec **Capability**. Relier la mission à chacune par **Capability Exploitation**.

## 3. Fonctions et échanges : trois vues de travail

### L’enfant joue

Créer `[SAB] Architecture View of Child Plays Scenario`. Garder le système au centre, insérer `Child` à gauche et `Projectile` à droite avec **Actors**. Étendre leurs cadres verticalement. Ajouter les **Allocated Functions** de `Child`, puis remplacer sa fonction SA trop générale `Play with toy` par les fonctions ci-dessous. Sélectionner la fonction en **System Analysis** et non l’activité correspondante en OA avant **Edit → Delete from Model**. La suppression doit retirer aussi les échanges SA qui en dépendaient. Garder `Retrieve toy from storage`.

Avec **System Function**, créer les fonctions à l’intérieur de leur bloc, ce qui enregistre aussi l’allocation :

| Bloc | Fonctions à ajouter |
| --- | --- |
| Child | `Apply energy to toy` ; `Stop applying energy to toy` ; `Load projectile` ; `Issue release command` |
| System | `Store energy` ; `Detect energy limit` ; `Arm system` ; `Hold projectile` ; `Detect release command from child` ; `Transfer energy to projectile` ; `Launch projectile` |
| Projectile | `Rest in toy` ; `Fly and land` |

Créer les connexions avec **Functional Exchange**, source puis cible. Le libellé sous chaque paire est le **Name** de l’échange :

- `Retrieve toy from storage` → `Apply energy to toy` : `Toy catapult in play area`.
- `Apply energy to toy` → `Store energy` : `Energy from child`.
- `Store energy` → `Detect energy limit` : `Stored energy level`.
- `Detect energy limit` → `Arm system` : `Energy limit reached`.
- `Arm system` → `Stop applying energy to toy` : `System armed`.
- `Stop applying energy to toy` → `Load projectile` : `System armed but unloaded`.
- De `Load projectile`, deux échanges distincts nommés `Projectile in system` vers `Rest in toy` et `Hold projectile`. Ne pas les confondre ni les remplacer par un seul.
- `Load projectile` → `Issue release command` (Child) : `System armed and loaded`.
- `Issue release command` (Child) → `Detect release command from child` : `Release command`.
- `Detect release command from child` → `Transfer energy to projectile` : `Catapult disarmed`.
- `Transfer energy to projectile` → `Launch projectile` : `Energy transfer complete`.
- `Launch projectile` → `Fly and land` : `Energy transferred`.

Le routage rectiligne est un choix de mise en page. Vérifier les 13 échanges et les allocations sans déduire une séquence de la seule position des blocs.

### Le parent fait intervenir le train

Cloner la vue précédente sous le nom `[SAB] Architecture View of Parent Teaches Scenario`. Ajouter `Parent` à gauche du système et `Toy Train` à droite. Créer `Position catapult beside toy train track` et `Start toy train` dans `Parent`, puis `Travel around track` et `Issue release command` dans `Toy Train`, et `Detect release command from toy train` dans `System`. Masquer les deux fonctions de la branche correspondant à la commande de l’enfant, sans les supprimer du modèle.

Ajouter la branche propre au train en partant de `Load projectile` :

- → `Position catapult beside toy train track` par `System armed and loaded`.
- → `Start toy train` par `Catapult in position`.
- → `Travel around track` par `Start train command`.
- → `Issue release command` (**Toy Train**) par `Catapult encountered beside track`.
- → `Detect release command from toy train` par `Release command from toy train`.
- → `Transfer energy to projectile` par `Catapult disarmed`. À ce point, les deux branches rejoignent le même chemin fonctionnel.

Il y a deux fonctions homonymes `Issue release command`. Vérifier le propriétaire fonctionnel dans le modèle avant de choisir une extrémité.

### Une tentative de mauvais usage met en jeu la sécurité

Créer `[SAB] Architecture View of Child Launches Pet Scenario`. Insérer `Child` et créer l’acteur `Pet Gerbil`. Le scénario décrit un refus d’usage qui protège l’animal ; il n’est pas un parcours de réussite. Créer `Attempt to load pet gerbil as projectile` dans `Child`, `Limit size of projectiles accepted` dans `System`, et `Escape catapult` dans `Pet Gerbil`. Relier la tentative à la fonction de limitation par `Pet gerbil`, puis la limitation à `Escape catapult` par `Catapult access denied`. Aucun critère de dimension ni réalisation physique n’est demandé ici.

## 4. Scénarios d’échanges explicites

Créer les vues via **Create a new Exchange Scenario** et choisir leur capacité. La vue comporte déjà la ligne de vie de `System`. Utiliser **Actors** pour les autres, **Allocated Function** pour poser les fragments, puis **Functional Exchange** pour ajouter des messages en sélectionnant les **échanges déjà créés**. Pour un échange interne au même acteur, cliquer deux fois sur la même ligne de vie à la bonne hauteur. Ajuster l’étendue des fragments ; s’aider de l’**Outline** si les messages dépassent de la fenêtre.

- `[ES] Child Plays Scenario` sous `Entertain Child` : lignes `Child`, `System`, `Projectile`. Insérer les 13 échanges du parcours correspondant avec leurs fragments. Mettre les deux messages homonymes après le chargement, chacun vers son destinataire, avant la commande de déclenchement.
- `[ES] Parent Teaches Scenario` sous `Engage Parent` : utiliser les six échanges de la branche train. Les fragments sont `Load projectile`, `Position catapult beside toy train track`, `Start toy train`, `Travel around track`, la commande du train, sa détection et `Transfer energy to projectile`. Des notes graphiques peuvent expliciter que la première et la dernière de ces fonctions délimitent la variante par rapport au scénario précédent.
- `[ES] Child Launches Pet Scenario` sous `Provide Safety` : 3 lignes de vie, les 3 fonctions et les 2 messages du mauvais usage. Le premier message vise le système, le second va de celui-ci vers l’animal.

## 5. Deux chaînes fonctionnelles

Créer `[SDFB] Root System Function - Chains`. Insérer les fonctions du parcours nominal avec **Functions**. Laisser de côté les trois fonctions de mauvais usage et les deux fonctions de transition `Demonstrate novel use of toy` et `Return toy to storage`. Utiliser **Arrange Selection**, puis déplacer les blocs pour séparer les deux branches.

Sur le chemin de `Retrieve toy from storage` à `Fly and land`, sélectionner toutes les liaisons continues qui passent par `Detect release command from child`. Ne pas retenir les deux ramifications courtes vers `Rest in toy` et `Hold projectile`. Lancer **Functional Chain → Create a Functional Chain** et nommer `Single Shot Functional Chain`. Refaire avec les six liaisons via le train à la place du déclenchement de l’enfant, puis nommer `Train Shot Functional Chain`. Si la commande n’apparaît pas, vérifier la continuité des échanges, puis essayer une nouvelle sélection sans les branches latérales.

## 6. Hiérarchie fonctionnelle et architecture intégrée

Créer `[SFBD] Root System Function - Breakdown` ; distinguer les fonctions allouées aux acteurs de celles du système. Avec **System Function**, ajouter quatre fonctions de synthèse. **Contained In** s’applique de l’enfant vers le conteneur :

- `Arm` contient `Store energy`, `Detect energy limit`, `Arm system`.
- `Load` contient `Limit size of projectiles accepted` et `Hold projectile`.
- `Fire` contient les deux fonctions de détection de la commande de déclenchement.
- `Launch` contient `Transfer energy to projectile` et `Launch projectile`.

Créer ensuite `[SAB] Toy Catapult System`. Disposer le système au centre et ajouter tous les acteurs concrets, sans le générique `Toy`. Dans chaque bloc, afficher via **Allocated Functions** :

- Pour `Pet Gerbil` et `Projectile`, toutes leurs fonctions.
- Pour `Parent`, toutes sauf `Demonstrate novel use of toy`.
- Pour `Toy Train` et `Child`, toutes leurs fonctions.
- Pour `System`, privilégier `Arm`, `Load`, `Fire`, `Launch`. Les contours pointillés distinguent ici les fonctions agrégées.

Ajouter l’échange `Toy abandoned in play area` de `Fly and land` à `Return toy to storage`. Uniformiser les dimensions de blocs selon un élément de référence sélectionné en dernier, distribuer les espaces et repositionner les ports si la vue est illisible. Ces retouches ne doivent pas changer les extrémités sémantiques.

Cloner cette vue deux fois : `Toy Catapult System Single Shot Chain` et `Toy Catapult System Train Shot Chain`. Dans chaque clone, insérer la chaîne correspondante avec **Functional Chains**. Contrôler que le chemin mis en évidence bifurque par la bonne fonction de détection sans fusionner les deux commandes homonymes.

**Contrôle final.** Une mission liée à l’OA, trois capacités, trois scénarios (13, 6 et 2 messages), deux chaînes distinctes et quatre groupes de fonctions système. Le modèle archivé conserve aussi un échange résultant de la transition OA, `Toy transferred to parent` ; la vue intégrée ne montre pas obligatoirement tous les échanges de transition. La disposition exacte des blocs et des ports n’est pas imposée. L’archive du modèle permet de comparer le résultat, mais elle ne remplace pas un projet de construction.
