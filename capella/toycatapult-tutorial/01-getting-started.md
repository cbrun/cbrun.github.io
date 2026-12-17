---
layout: "page"
lang: "en"
title: "Getting Started"
permalink: "/capella/toycatapult-tutorial/01-getting-started.html"
author: "toycatapult"
share: false
---

[Original archived page](https://web.archive.org/web/20251114213308/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/GettingStarted.html) · [Tutorial contents](/capella/toycatapult-tutorial/)

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Reproduced from the Internet Archive with permission from Peter Jackson.

Last updated on 15 Apr. 2023.

By completing the steps in this section, you will create your Capella project and become familiar with the Capella user interface.

[1. Installation](#Installation) [2. Workspace](#Workspace) [3. User Interface](#UserInterface) [4. New Capella Project](#NewCapellaProject) <span id="Installation"></span>

## 1. Installation

The steps to install Capella are explained in this section. For further information you may visit the PolarSys help page at [Installation Guide](https://web.archive.org/web/20251114213308/https://github.com/eclipse/capella/blob/master/doc/plugins/org.polarsys.capella.ui.doc/html/Installation%20Guide/How%20to%20install%20Capella%20and%20Addons.mediawiki#table-of-contents).

### Prerequisites

Capella requires a 64-bit operating system. Beginning with Capella 6.0, the Java environment is built into the distribution. There is no need to install Java separately. This tutorial is based on the 64-bit version Capella 6.0.

### Installation Procedure

*Archive note: the [Capella 6.0 distribution is available from the Eclipse Foundation archive](https://archive.eclipse.org/justj/?file=capella%2Fcore%2Fproducts%2Freleases%2F6.0.0).*

1.  Visit the Download page of Capella at [Capella Download Page](https://web.archive.org/web/20251114213308/http://www.polarsys.org/capella/download.html) and click the **Get Capella** button to download the latest version. This tutorial is based on version 6.0.
2.  You will download a zipped folder (eg: capella-6.0.0.202209090800-win32-win32-x86_64.zip). Unzip the folder and move the contents to a desired location (eg: "Documents/Capella_6_0". You may delete the zipped folder after this step.
3.  To run the program, double-click **capella.exe** in the top folder. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/1.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/1.png" alt="Getting Started — figure 1" loading="lazy" decoding="async" /></a>

<span id="Workspace"></span>

## 2. Workspace

Each time you start Capella, you will be prompted with the following dialogue to select a **workspace**. We recommend choosing a directory separate from the folder in which you installed Capella. You may skip this step next time by checking the **Use this as the default and do not ask again** option.

<a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/2.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/2.png" alt="Getting Started — figure 2" loading="lazy" decoding="async" /></a>

The workspace is basically a folder where your project files will be stored. You may have multiple projects in the same workspace. Note also that you may work on multiple projects simultaneously by starting Capella multiple times on different workspaces.

1.  Create a folder named "CapellaTutorial".
2.  In the dialogue, click **Browse** and select the "CapellaTutorial" folder you just created as the workspace; then click OK.

<span id="UserInterface"></span>

## 3. User Interface

Eclipse is a general purpose package for graphical modeling systems. The version we are using has been customized for the Capella system. As a result, some of the user interface features you will see are common to all Eclipse applications while others are customized to Capella. Capella will start with a custom **Welcome** page. You may start or import a Capella project, or visit the Capella Wiki or Forum using this page. We will close this Welcome page and start discovering the user perspective.

<a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/3.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/3.png" alt="Getting Started — figure 3" loading="lazy" decoding="async" /></a>

1.  Close the **Welcome** page by clicking the **x** icon. You will see the modelling environment, which has no open project yet.

<a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/4.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/4.png" alt="Getting Started — figure 4" loading="lazy" decoding="async" /></a>

We will focus on and use three main parts of the user interface.

- The part designated with **A** is the working area where we will build our diagrams and models.
- The left-hand-side area designated with **B** is the project explorer, which will allow us to navigate the project objects.
- In the area at the bottom designated with **C**, we currently see three tabs: **Properties**, **Information**, and **Semantic Browser**. We will not use the **Information**; hence, we will close it. Instead, we will add the **Outline** view.

1.  Click the **x** icon next to the **Information** tab to close the view.  
    Next, click **Window → Show View → Other** in the top menu. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/5.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/5.png" alt="Getting Started — figure 5" loading="lazy" decoding="async" /></a> Select **General → Outline** and click OK. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/6.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/6.png" alt="Getting Started — figure 6" loading="lazy" decoding="async" /></a> You will see that the view is located within the bottom pane. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7.png" alt="Getting Started — figure 7" loading="lazy" decoding="async" /></a> Next, close the FastLinker tab and drag the **Outline** tab into the **Project Explorer** tab. The Outline tool is more useful than the FastLinker. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7a.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7a.png" alt="Getting Started — figure 8" loading="lazy" decoding="async" /></a> Resize the areas so that they look like this: <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7b.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/7b.png" alt="Getting Started — figure 9" loading="lazy" decoding="async" /></a>

We will discuss more of the functionalities of these views as we proceed; however, we have a summary below:

**Properties** view will display the attributes or properties of any modelling object in focus.

**Semantic Browser** view will display the relations of the object in view with other modelling objects. It allows quick navigation to the related objects.

**Outline** view will display a high-level view of any diagram. It is especially useful when dealing with very large diagrams. The view allows easy navigation within the diagram.

As a final note, you have seen that Eclipse is flexible in modifying your perspective (show/hide views, resize/relocate views, etc), and you are free to change the perspective as needed.

<span id="NewCapellaProject"></span>

## 4. New Capella Project

Now that we have prepared our user perspective, we are ready to start our new project, all about designing a Toy Catapult.

1.  Click the **File → New → Capella Project** in the top menu. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/8.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/8.png" alt="Getting Started — figure 10" loading="lazy" decoding="async" /></a> You will be prompted with the following dialogue, where you will enter the name of the project (**ToyCatapult**) and click "Next". <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9.png" alt="Getting Started — figure 11" loading="lazy" decoding="async" /></a> In the next dialogue, uncheck the box called "EPBS Architecture" because this tutorial will not need it. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9a.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9a.png" alt="Getting Started — figure 12" loading="lazy" decoding="async" /></a> In the next dialogue, uncheck the boxes called "EPBS Architecture" and "Physical Architecture" because this tutorial will not need them. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9b.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9b.png" alt="Getting Started — figure 13" loading="lazy" decoding="async" /></a> The final dialogue is blank. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9c.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/9c.png" alt="Getting Started — figure 14" loading="lazy" decoding="async" /></a> Click "Finish". Note that it may take some time until the new project is created. Once the process is finished, you will see your project in the **Capella Project Explorer**. Furthermore, the **Workflow of ToyCatapult** window will be opened. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/10.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/10.png" alt="Getting Started — figure 15" loading="lazy" decoding="async" /></a>

### Capella Project Explorer

In **Capella Project Explorer**, you will see files with three different extensions (afm, aird, capella). We will be using the **ToyCatapult.aird** file.

Under **ToyCatapult.aird**, you will see two folders: **ToyCatapult** and **Representations per category**. As you create diagrams and modeling entities, they will be placed under these folders automatically and arranged into logical categories.

#### ToyCatapult.aird → ToyCatapult

Expand the **ToyCatapult** folder under **ToyCatapult.aird**. You will see four subfolders. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/11.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/11.png" alt="Getting Started — figure 16" loading="lazy" decoding="async" /></a> Each subfolder corresponds to a different stage of the system design process. In this tutorial, we will have a different section for each of these stages. Although we have not defined any object yet, you may expand these folders to explore the subfolders for a preview of the categories of objects that we will create.

Any object we create during the design process will be located under the appropriate subfolder within the appropriate stage. We create the objects using diagrams and the allocation is carried out automatically.

#### ToyCatapult.aird → Representations per category

Next, expand the **Representations per category** folder under **ToyCatapult.aird**. You will observe five subfolders: one for each of three stages, one for **common** and one for **architecture description**. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/12.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/12.png" alt="Getting Started — figure 17" loading="lazy" decoding="async" /></a> Links to created diagrams will be located under appropriate subfolders with respect to the diagram type, and of course, under the appropriate design stage. The same diagram will have links to it within the ToyCatapult folder and within the Representations per category folder.

### Workflow of ToyCatapult

This window is opened automatically every time you start a new project. Although it is not essential, the window provides guidance in the suggested order of creating diagrams to define your system. In this tutorial, we will follow this sequence to some extent.

In case you close the **Workflow** window, you may reopen it anytime.

- Close the **Workflow** window by clicking the **x** icon. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/16.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/16.png" alt="Getting Started — figure 18" loading="lazy" decoding="async" /></a> Now reopen it by right-clicking **ToyCatapult.aird** and clicking **Open Activity Explorer**. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/13.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/13.png" alt="Getting Started — figure 19" loading="lazy" decoding="async" /></a>

Let us take a closer look to the **Workflow of ToyCatapult** window. <a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/14.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/14.png" alt="Getting Started — figure 20" loading="lazy" decoding="async" /></a> You will observe a button for each of the five sequential design stages. Whenever, you click any of these buttons, you will navigate to the page of the corresponding stage. Alternatively, you may use the tabs at the bottom of the window to navigate.

We will use the first four of these tabs in the following sections (we skip Physical Architecture and EPBS); however, it would be useful for you to read the brief explanations of the design stages provided in the **Workflow** tab.

*Source cited in the original tutorial:*

Ackoff, R. L., & Pourdehnad, J. (2001). On misdirected systems. Systems Research and Behavioral Science, 18(3), 199-205.
