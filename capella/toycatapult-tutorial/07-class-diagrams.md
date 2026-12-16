---
permalink: /capella/toycatapult-tutorial/07-class-diagrams.html
layout: page
lang: en
title: "07. Class diagrams: three uses in design"
share: false
---

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation by Cédric Brun.

[Tutorial contents](./)

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113702im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgClassDiagrams/1.PNG)

[Archived original chapter](https://web.archive.org/web/20250826113701/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ClassDiagrams.html) · [Illustrations](illustrations.html)

These examples are independent of the main walkthrough. The mechanical ToyCatapult example does not need a data model. If you recreate these diagrams, work in a copy: newly created classes and associations belong in the **Data** folder for that level. In an appropriate Workflow tab, choose **Transverse Modeling → [CDB] Create a new Class Diagram**. Most of the work uses **Class**, **Association** and **Generalization** from the palette.

## Context: show the interfaces

In `[CDB] Operational Context`, place `Toy-Catapult-Concept` at the center and surround it with stakeholders and other contextual entities. Use **Class** for the nodes and **Association** for the links, with rectilinear lines. For example, connect `Parent` to `Toy-Catapult-Concept` and use **Properties** to name the appropriate association role `stores`. The association itself can keep its generated name, `DataAssociation34` in the example. If the label does not appear on the expected end, inspect both roles and their direction. Also check that a reader can see that the child retrieves the toy from storage and plays with it.

## Classification: keep track of alternatives

In `[CDB] Context Classification`, use one **Class** per option and organize the tree with **Generalization**. Use rectilinear lines and, where helpful, add a **Note** behind nodes to label a group of options. The example leads to a trebuchet concept. Keep the unchosen branches so that you can revisit an earlier decision if the selected option proves unsuitable.

## Influence: connect a proposed change to its effects

1. In `[CDB] Influence Diagram`, add `Entertainment-Pleasure` and connect influences such as `Narrative`, `Humour`, `Challenge`, `Anticipation` and `Sensory Stimulation`. Show intermediate links too, for example `Personality` influencing `Narrative`. Use associations and roles as in the context view, this time with oblique lines. This first view describes the existing situation.
2. Clone the view as `[CDB] Value Proposition`. Add `Toy-Catapult-Concept` and show how it could add to the experience: a battle-themed story, a toy with personality, the challenge of hitting a target, the wait before release, tactile materials, and visual details such as shapes and colors. These are hypotheses about what makes the toy fun; the view does not measure those effects.

[Case studies](08-case-studies.html)

[Original figures for this chapter](historical-figures.html#archive-classdiagrams)
