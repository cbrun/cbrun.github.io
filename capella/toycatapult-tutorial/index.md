---
layout: "page"
lang: "en"
seoTitle: "Capella 6.0 Tutorial: ToyCatapult"
description: "The original ToyCatapult tutorial by Uğur Arıkan and Peter Jackson, restored with its illustrations and Capella project."
title: "Introduction to Arcadia with Capella"
permalink: "/capella/toycatapult-tutorial/"
author: "toycatapult"
share: false
---

[Original archived page](https://web.archive.org/web/20250612104103/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/index.html) · [Tutorial contents](/capella/toycatapult-tutorial/)

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Reproduced from the Internet Archive with permission from Peter Jackson.

## Tutorial contents

1. [Getting Started](/capella/toycatapult-tutorial/01-getting-started.html)
2. [Operational Analysis](/capella/toycatapult-tutorial/02-operational-analysis.html)
3. [System Analysis](/capella/toycatapult-tutorial/03-system-analysis.html)
4. [Logical Architecture](/capella/toycatapult-tutorial/04-logical-architecture.html)
5. [Physical Architecture](/capella/toycatapult-tutorial/05-physical-architecture.html)
6. [Document Generation](/capella/toycatapult-tutorial/06-document-generation.html)
7. [Class Diagram](/capella/toycatapult-tutorial/07-class-diagrams.html)
8. [Case Studies](/capella/toycatapult-tutorial/08-case-studies.html)

Last updated on 15 Apr. 2023.

[Download the authors’ original Capella 6.0 project](/capella/toycatapult-tutorial/archive-assets/Downloads/ToyCatapultExport.zip) · [Install Capella 6.0 from the Eclipse archive](https://archive.eclipse.org/justj/?file=capella%2Fcore%2Fproducts%2Freleases%2F6.0.0)

**Reading this edition.** The original site distinguishes numbered project tasks from optional bulleted exercises with colored rules. The list structure is retained here; the site styling is different.

This site provides a tutorial based on the **Arcadia** design stages using the dedicated tool **Capella**. The Arcadia and Capella ecosystem supports Model-Based System Engineering and Architecture Definition with the goal of using the approaches on large-scale projects. The approach has been successfully tested and implemented in large industrial projects. Detailed information about the method and tool can be obtained at the **PolarSys** project and wiki pages:

[http\://polarsys.org/capella/](https://web.archive.org/web/20250612104103/http://polarsys.org/capella/) [https\://wiki.polarsys.org/Capella](https://web.archive.org/web/20250612104103/https://wiki.polarsys.org/Capella)  
  
  

The tutorial follows the steps to design a **Toy Catapult** to enable a parent and child to have fun together. This example is adapted from the book **Jackson, P. L. (2009). Getting design right: a systems approach. CRC Press**. The tutorial blends the Getting Design Right approach with the Arcadia method and it expresses our modelling preferences and opinions.

<span id="ToyCatapultProject"></span>

## Toy Catapult Project

In this tutorial, we will work on a project related to building a Toy Catapult. The project is initiated by the grandparent of a child. The objective is to design a toy that allows the child's parent and the child to play together and have fun. The objective and design features will be detailed in the succeeding sections.

We will follow the Arcadia design stages in this project. The design seems like a relatively simple task so it may seem odd to apply such a rigorous process. On the other hand, the simplicity allows us to focus on understanding the design process without having to generate excessive detail.

The Toy Catapult project and design processes are adapted from the book:  
[Jackson, P. L. (2009). Getting design right: a systems approach. CRC Press.](https://web.archive.org/web/20250612104103/https://www.crcpress.com/Getting-Design-Right-A-Systems-Approach/Jackson/p/book/9781439811153) .

<a href="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/15.png" class="tutorial-figure"><img src="/capella/toycatapult-tutorial/archive-assets/ImgGettingStarted/15.png" alt="Introduction to Arcadia with Capella — figure 1" loading="lazy" decoding="async" /></a>

*Example toy catapult in the market: Pathfinders Medieval Catapult Wooden Kit*

  
  

Tasks in this tutorial are separated into two groups: (1) tasks that need to be performed to complete the design, and (2) side tasks to exercise the Capella tools / features.

1.  Whenever you observe an item like this (with a task number in green next to green dotted line), **you need to complete this task** to be able to complete the project.

- On the other hand, whenever you observe an item like this (with a red bullet next to a red dotted line), **this task is not directly related** to the design of our project. However, we still recommend you complete such tasks as they aim to speed up your development skill.

If your interest is in finding a complete Capella model, you may skip the tutorial entirely and simply download the completed model. Instructions for downloading and importing the model are on the [DOCUMENT GENERATION](/capella/toycatapult-tutorial/06-document-generation.html) page.

## Contact

For the original contact information, see the archived page linked above.

*Source cited in the original tutorial:*

Ackoff, R. L., & Pourdehnad, J. (2001). On misdirected systems. Systems Research and Behavioral Science, 18(3), 199-205.
