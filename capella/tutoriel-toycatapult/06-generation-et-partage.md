---
layout: page
lang: fr
title: "06. Générer et partager les résultats"
share: false
---

Tutoriel original : **Uğur Arıkan et Peter Jackson**, Singapore University of Technology and Design (version Capella 6.0). Adaptation en français : Cédric Brun.

[Sommaire du tutoriel](./)

![Exemple de la représentation dans le rejeu Capella](images/64-reimport-lab-final.jpg)

*Illustration : capture du rejeu de Cédric Brun, sur une version plus récente de Capella.*

[Voir la capture de Capella 6.0 publiée par les auteurs](https://web.archive.org/web/20250826113656im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgDocumentGeneration/24.PNG)

[Chapitre original archivé](https://web.archive.org/web/20250826113655/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/DocumentGeneration.html) · [Illustrations](illustrations.html)

Après l'architecture logique, choisissez le format selon le destinataire : images pour un document, HTML pour la consultation, ZIP de projet pour retravailler le modèle dans Capella. Travaillez dans une copie si vous devez installer un complément ou migrer un projet.

## Images des représentations

1. Dans **Capella Project Explorer**, clic droit sur le projet `ToyCatapult`, puis **New → Folder** ; créez `Images`.
2. Clic droit sur `ToyCatapult.aird` → **Export representations as images**. Sélectionnez le dossier `Images`, validez et attendez la génération.
3. Ouvrez une image depuis le dossier et vérifiez que le diagramme, ses libellés et son cadrage sont lisibles. Toute modification ultérieure du modèle demande de réexporter les images concernées.

## Documentation XHTML (en option)

1. Utilisez une version du complément **XHTML Documentation Generation** compatible avec votre installation Capella. Pour le *dropin* décrit avec Capella 6.0, décompressez l'archive, copiez le dossier `CapellaXHTMLDocGen` dans `dropins` du produit, puis redémarrez sur le même espace de travail. Ne mélangez pas versions d'extension et de produit sans vérifier la compatibilité.
2. Dans l'Activity Explorer de ToyCatapult, ouvrez **Documentation** et renseignez l'introduction souhaitée. Dans les propriétés des éléments, **Summary** et **Description** peuvent préciser leur rôle.
3. Créez `HTML` avec **New → Folder** sur le projet. Clic droit sur `ToyCatapult.aird` → **HTML Documentation Generation**. Choisissez `HTML`, puis **Finish**.
4. Ouvrez `HTML/output/index.html`, sélectionnez `ToyCatapult` et vérifiez l'introduction, l'arbre de navigation, une fiche d'élément et un diagramme. Si vous devez transmettre le résultat, archivez le dossier complet, puis testez la copie dans un autre emplacement : une page index seule ne suffit pas et la présence de liens vers des fichiers locaux peut rendre certaines images non portables.

## ZIP du projet

Depuis **File → Export → General → Archive File**, faites **Next**, cochez le projet `ToyCatapult`, choisissez un fichier de destination et cliquez sur **Finish**. Vérifiez que l'archive contient notamment `.project`, `ToyCatapult.aird`, `ToyCatapult.capella` et `ToyCatapult.afm`. Une archive du projet n'inclut ni l'application Capella ni le complément XHTML.

## Importer le projet fourni par les auteurs

Utilisez [ToyCatapultExport.zip](https://web.archive.org/web/20250829154459id_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/Downloads/ToyCatapultExport.zip), l'archive Capella 6.0 d'origine. Conservez-la intacte. Une version Capella plus récente peut imposer une migration ; effectuez-la sur une copie et ne l'assimilez pas à la vérification d'origine en 6.0.

1. **File → Switch Workspace → Other → Browse**, choisissez un dossier vide, par exemple `ToyCatapultImport`, puis **Launch**. Fermez l'écran de bienvenue si nécessaire.
2. Dans le nouvel espace, sélectionnez **File → Open Projects from File System**, cliquez sur **Archive**, choisissez le ZIP et cochez le projet `ToyCatapult`. Faites **Finish**.
3. Ouvrez `ToyCatapult.aird`. Dans les représentations, ouvrez `[OAIB] Root Operational Activity` et contrôlez le contenu. Pour vérifier aussi le niveau logique, ouvrez `[LAB] Logical Architecture Final`.

[Diagrammes de classes](07-diagrammes-de-classes.html)
