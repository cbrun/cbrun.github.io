---
permalink: /capella/toycatapult-tutorial/01-getting-started.html
layout: page
lang: en
title: "01. Getting started with Capella 6.0"
share: false
---

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design.

[Contents](./) · [Archived original chapter](https://web.archive.org/web/20251114213308/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/GettingStarted.html) · [Next: Operational analysis](02-operational-analysis.html)

## 1. Installation

Use the 64-bit Capella 6.0 distribution for your operating system. Capella 6.0 packages its Java runtime. Download the distribution from the [Capella site](https://mbse-capella.org/download.html), extract it to a separate program directory, and start Capella. On Windows, launch `capella.exe` from the extracted directory.

## 2. Workspace

Create an empty folder called `CapellaTutorial`, outside the installation directory. At startup choose **Browse**, select that folder and confirm. A workspace can contain several projects. Use a second workspace if you want to inspect the authors’ original project without mixing it with the one you create here.

## 3. User interface

Close the **Welcome** page. The centre of the screen is the editor area; **Capella Project Explorer** is on the left. **Properties** shows the settings of the selected object. **Semantic Browser** shows links between objects and provides navigation to related elements.

*Tool exercise.* Close the **Information** tab. Choose **Window → Show View → Other → General → Outline**, then close **FastLinker** if it is visible and drag **Outline** to the Project Explorer area. Resize the panes to suit your screen. Outline shows the whole diagram and helps navigate a large editor. The arrangement of views does not alter the model.

## 4. New Capella project

1. Choose **File → New → Capella Project**. Enter `ToyCatapult` and click **Next**.
2. In the architecture options, clear **EPBS Architecture** and **Physical Architecture** wherever offered. The project is worked through Operational Analysis, System Analysis and Logical Architecture. Leave the remaining settings at their defaults and click **Finish**.
3. When the project is ready, find its `.afm`, `.aird` and `.capella` files in the explorer. Work from `ToyCatapult.aird`. Expand **ToyCatapult** below it to browse the model by architecture, and **Representations per category** to browse the diagram types. Two entries can open the same representation; they are not duplicate diagrams.
4. Close **Workflow of ToyCatapult**, then right-click `ToyCatapult.aird` and select **Open Activity Explorer**. Browse the stage buttons or the tabs underneath and leave **Operational Analysis** available for the next chapter.

[Original screenshot of the Capella 6.0 project assistant](https://web.archive.org/web/20250826113700im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgGettingStarted/9.PNG)

![Project creation in the separate replay](images/01-assistant.jpg)

*Screenshot from a later Capella replay.*

**Checkpoint:** the project is called ToyCatapult, the Activity Explorer reopens, and no domain elements have been created yet.

[Original figures for this chapter](historical-figures.html#archive-gettingstarted)
