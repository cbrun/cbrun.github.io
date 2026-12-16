---
permalink: /capella/toycatapult-tutorial/06-document-generation.html
layout: page
lang: en
title: "06. Generating and sharing project outputs"
share: false
---

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation by Cédric Brun.

[Tutorial contents](./)

![Diagram from the Capella walkthrough](images/64-reimport-lab-final.jpg)

*Screenshot from Cédric Brun’s walkthrough on a later version of Capella.*

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113656im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgDocumentGeneration/24.PNG)

[Archived original chapter](https://web.archive.org/web/20250826113655/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/DocumentGeneration.html) · [Illustrations](illustrations.html)

Once the logical architecture is complete, choose an export for your audience: images for a document, HTML for browser-based review, or a ZIP project for someone who will continue working in Capella. Use a copy when installing an add-on or migrating a model.

## Export representations as images

1. In **Capella Project Explorer**, right-click the `ToyCatapult` project, choose **New → Folder** and create `Images`.
2. Right-click `ToyCatapult.aird` and choose **Export representations as images**. Select the `Images` folder and confirm.
3. Open an image from the folder. Check the diagram, labels and framing before including it in a document. Export the affected images again if the model changes.

## Generate XHTML documentation (optional add-on)

1. Choose a version of **XHTML Documentation Generation** compatible with your Capella install. For the drop-in used with Capella 6.0, extract the archive, copy `CapellaXHTMLDocGen` into the product’s `dropins` folder and restart in the same workspace. Check compatibility before combining different product and add-on versions.
2. In the ToyCatapult Activity Explorer, open **Documentation** and write an introduction for the model. You can also use **Summary** and **Description** in individual model elements’ properties.
3. Create an `HTML` folder using **New → Folder** on the project. Right-click `ToyCatapult.aird` and choose **HTML Documentation Generation**. Select `HTML` and click **Finish**.
4. Open `HTML/output/index.html`, select `ToyCatapult`, and check the introduction, navigation tree, an element page and a diagram. If you share the output, package the entire folder and test a copy from another location. An index page alone is insufficient, and references to local files can make some images non-portable.

## Export the Capella project as a ZIP

Choose **File → Export → General → Archive File**, click **Next**, select the `ToyCatapult` project, choose a destination file and click **Finish**. Check for `.project`, `ToyCatapult.aird`, `ToyCatapult.capella` and `ToyCatapult.afm` in the archive. A project ZIP does not contain Capella itself or the XHTML add-on.

## Import the authors’ project

Download [ToyCatapultExport.zip](https://web.archive.org/web/20250829154459id_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/Downloads/ToyCatapultExport.zip), the original Capella 6.0 project archive. Keep an unmodified copy. A later Capella version may require migration. Migrate a working copy and record that separately from a test on 6.0.

1. Choose **File → Switch Workspace → Other → Browse**, select an empty directory such as `ToyCatapultImport` and choose **Launch**. Close the welcome screen if needed.
2. In the new workspace, choose **File → Open Projects from File System**, click **Archive**, choose the ZIP and select the `ToyCatapult` project. Click **Finish**.
3. Open `ToyCatapult.aird`. Open the `[OAIB] Root Operational Activity` representation and check its contents. To check the logical model as well, open `[LAB] Logical Architecture Final`.

[Class diagrams](07-class-diagrams.html)

[Original figures for this chapter](historical-figures.html#archive-documentgeneration)
