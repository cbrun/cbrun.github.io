---
permalink: /capella/toycatapult-tutorial/05-physical-architecture.html
layout: page
lang: en
title: "05. Physical architecture: reading a complete example"
share: false
---

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation by Cédric Brun.

[Tutorial contents](./)

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113658im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgPhysicalArchitecture/1.PNG)

[Archived original chapter](https://web.archive.org/web/20250826113657/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/PhysicalArchitecture.html) · [Illustrations](illustrations.html)

The ToyCatapult walkthrough ends at **Logical Architecture**. This chapter uses an example to show what comes next; it does not add a physical architecture to the catapult project. Open the **In-Flight Entertainment System** sample in the `samples` folder of the Capella distribution used by the authors. If your distribution does not include it, use the two figures linked from the gallery.

## Compare the two views

1. Open the full IFE physical architecture diagram. Identify the system boundary, actors, physical components, their allocated functions and exchanges. Compare it with the Catapult LAB: the notation can look similar, but the physical view records implementation and deployment choices.
2. Find the `Start Playing VOD Movie` functional chain and open its focused view. Follow the actors, components and functions involved in this behavior. Compare that view with the full diagram to see what has been hidden without being deleted from the model.
3. For a project of your own, use a **Physical Component Breakdown** to decompose the system. Use a **Physical Data Flow** view to work through interfaces and exchanges, and a **Physical Function Breakdown** if implementation choices call for finer functions. Consider separate diagrams for exchanges inside a component and for those between components.

**Checkpoint:** Distinguish a logical responsibility from its implementation (hardware, software, deployment or interface), and choose a view sized for the question you need to answer.

[Generating and sharing project outputs](06-document-generation.html)

[Original figures for this chapter](historical-figures.html#archive-physicalarchitecture)
