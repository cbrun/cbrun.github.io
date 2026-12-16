---
layout: page
lang: fr
title: "01. Démarrer avec Capella 6.0"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

![Exemple de la représentation dans le rejeu Capella](images/01-assistant.jpg)

*Illustration : capture du rejeu de Cédric Brun, sur une version plus récente de Capella.*

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113700im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgGettingStarted/9.PNG)

[Sommaire](./) · [Analyse opérationnelle](02-analyse-operationnelle.html) · [Chapitre des auteurs](https://web.archive.org/web/20251114213308/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/GettingStarted.html) · [Illustrations](illustrations.html)

**Objectif :** préparer un espace de modélisation et repérer ce qui relève des données du projet, des diagrammes et de la navigation.

## Installer et lancer

Le tutoriel a été écrit pour la distribution Capella 6.0 en 64 bits, qui inclut Java. Télécharger la distribution de cette version pour son système depuis le [site Capella](https://mbse-capella.org/download.html), décompresser dans un répertoire d'installation et lancer Capella (sur Windows : `capella.exe`). La distribution n'est pas fournie ici. Sur une version récente, les menus ou assistants peuvent différer.

Créer un dossier de travail vide `CapellaTutorial`, hors du répertoire d'installation. Au lancement, choisir **Browse** et sélectionner ce dossier comme workspace. Plusieurs projets peuvent coexister dans un workspace ; utiliser un autre workspace pour l'import du modèle de référence.

## Aménager les vues (exercice)

1. Fermer **Welcome**. Au centre, la zone d'édition accueillera les diagrammes ; à gauche, le **Project Explorer** donne accès aux objets et aux représentations.
2. En bas, garder **Properties** et **Semantic Browser** : la première vue modifie les propriétés de la sélection, la seconde navigue vers les objets qui lui sont liés. Fermer **Information** si la place est limitée.
3. Dans **Window → Show View → Other… → General → Outline**, ouvrir **Outline**. Fermer **FastLinker** si présent, puis déplacer **Outline** près du **Project Explorer**. **Outline** donne une vue d'ensemble du diagramme et permet de se déplacer sur une grande surface.
4. Redimensionner les panneaux si besoin. La disposition des vues n'affecte pas le modèle.

## Créer le projet (à réaliser)

1. **File → New → Capella Project**. Nommer le projet exactement `ToyCatapult`, puis **Next**.
2. Dans les assistants qui proposent les niveaux d'architecture, ne pas demander **EPBS Architecture** ni **Physical Architecture** pour ce projet, si ces options sont présentes. Le tutoriel construit OA, SA et LA. Passer les écrans restants sans modifier les valeurs par défaut et cliquer **Finish**.
3. Attendre la création. Dans le **Capella Project Explorer**, repérer les fichiers `.aird`, `.capella` et `.afm`. Travailler à partir de `ToyCatapult.aird` ; `.capella` contient le modèle sémantique et `.aird` porte la session et ses représentations.
4. Sous `ToyCatapult.aird`, déplier **ToyCatapult** pour voir les objets organisés par niveau ; déplier **Representations per category** pour retrouver les diagrammes par type. Un diagramme peut apparaître par ces deux accès sans être dupliqué.
5. Le **Workflow of ToyCatapult** sert de guide entre niveaux. Fermer cet onglet et vérifier qu'on peut le rouvrir : clic droit sur `ToyCatapult.aird` → **Open Activity Explorer**. Se familiariser avec les boutons et onglets des niveaux, puis laisser l'**Operational Analysis** disponible pour la suite.

**Contrôle :** le nom du projet est correct, l'Activity Explorer se rouvre, OA/SA/LA existent et aucun élément métier de l'exemple n'a encore été créé.
