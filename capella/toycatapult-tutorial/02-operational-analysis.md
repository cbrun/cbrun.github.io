---
permalink: /capella/toycatapult-tutorial/02-operational-analysis.html
layout: page
lang: en
title: "02. Operational Analysis"
share: false
---

Original tutorial: **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation: Cédric Brun.

[Tutorial contents](./)

![Operational entity scenario from the Capella replay](images/06-oes-jeu.jpg)

*Screenshot from Cédric Brun’s replay in a newer version of Capella.*

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113630im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgOperationalAnalysis/31.PNG)

[Archived original chapter](https://web.archive.org/web/20250826113623/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/OperationalAnalysis.html) · [Illustrations](illustrations.html)

**Goal.** Describe how a parent and child play together before deciding how the toy will be designed. The finished model should tie two scenarios to one operational capability and show what activities take place, who performs them, and what passes between them.

## 1. Operational Entity Breakdown

Open the **Activity Explorer** and select **Operational Analysis**. Create an **Operational Entity Breakdown** named `[OEBD] Operational Entities`. Use **Operational Actor** to add two actors and name them `Parent` and `Child` (F2 or **Properties → Name**).

The original chapter introduces `Toy` and `Toy Train` as a palette exercise. Include them if you plan to continue to System Analysis: the next chapter reuses both, and both are present in the reference ZIP. Add them with **Operational Entity**, then apply **Contained In** from `Toy Train` to `Toy`. In the explorer, check that the train is nested under the generic toy and that `Parent` and `Child` are contextual actors.

**Take care when deleting.** A creation tool adds an object to the model, so the object can also appear in other diagrams. **Delete from Model** removes the object and its dependent relationships; **Delete from Diagram** and **Hide element** only affect the current view. For the original optional exercise, use **Edit → Delete from Model** on `Child` in the breakdown diagram, review the impact dialog, and confirm on a disposable working copy. Verify that the actor disappears, then recreate it before moving on. Save with Ctrl+S. You can reopen diagrams under **Representations per category → Operational Analysis**.

## 2. Operational Capabilities

1. Create `[OCB] Operational Capabilities`. To reproduce the palette exercise, use the singular **Operational Actor** once, reopen the breakdown to confirm the new actor has appeared in the model, then delete that temporary actor and return to the empty capabilities view. Use **Operational Capability** to create `Entertain Child and Parent`. The intended outcome is for a four-year-old child and their parent to enjoy playing together safely.
2. Use **Operational Actors** and the transfer dialog to insert the existing `Child` and `Parent`. The plural tool reuses existing actors; **Operational Actor**, in the singular, creates one.
3. With **Involvement**, select the capability and then an actor. Repeat for the other actor. Check that the capability has two involvement links and that there are still only two human actors.
4. Optionally remove and reinsert `Child` to see the difference between removing a diagram element and deleting its actor. Finish with both actors and their involvement links visible.

## 3. Operational Activities

Create an **Operational Architecture** diagram named `Activities for Child Plays Scenario`. Add both actors with **Operational Actors** and stretch their frames into vertical swimlanes. Place each activity **inside** its actor’s frame to allocate it at creation:

- **Child**: `Retrieve toy from storage` and `Play with toy`.
- **Parent**: `Return toy to storage`.

Use **Interaction**, selecting the source and then the target. For a readable layout, try **Rectilinear Style Routing** and arrange activities in scenario order.

- `Retrieve toy from storage` → `Play with toy`: `Toy moved to play area`.
- `Play with toy` → `Return toy to storage`: `Toy abandoned in play area`.

## Operational Entity Scenarios

The architecture views give an overview of the activities. The entity scenarios make the order explicit and attach each path to its capability.

1. In Activity Explorer, choose **Create a new Operational Entity Scenario**, select `Entertain Child and Parent`, and name the representation `[OES] Child Plays with Toy`.
2. Add `Child` and `Parent` via **Operational Entities / roles**. Put the child's lifeline on the left because the child starts the scenario.
3. Use **Activity** to add the fragments `Retrieve toy from storage` and `Play with toy` to the child’s lifeline, in that order. Add `Return toy to storage` to the parent’s lifeline.
4. With **Interaction**, choose the positions on the relevant lifelines. For `Toy moved to play area`, click twice between the two child activities on the `Child` lifeline. For `Toy abandoned in play area`, start on `Child` and end on `Parent`. Check the source and target activities in the dialog and reuse the matching interaction when offered. Each source-target pair here should have one interaction in the model.
5. Adjust the height of the fragments and message areas so the sequence reads from top to bottom. Double-clicking an editor tab maximizes it; repeat to restore the usual layout.

In Project Explorer, use **Clone Diagram** and name the copy `Activities for Parent Teaches Scenario`. The clone reuses the actors and existing activities. Add `Demonstrate novel use of toy` inside `Parent`, then hide `Toy moved to play area` in this view only. Complete the interaction paths:

- `Retrieve toy from storage` → `Demonstrate novel use of toy`: `Toy transferred to parent`.
- `Demonstrate novel use of toy` → `Play with toy`: `Toy transferred to child`.
- Reuse `Toy abandoned in play area` at the end of this path.

Create `[OES] Parent Teaches Child` under the same capability. Place the child’s retrieval first, then the parent’s demonstration, the child’s play activity and the parent’s return to storage. Insert `Toy transferred to parent`, `Toy transferred to child` and `Toy abandoned in play area`, in that order. Check that the messages run child → parent → child → parent.

## 4. Operational Activity Interaction

1. Create `[OAIB] Root Operational Activity` and insert the four existing activities with **Operational Activities**. The associated interactions should appear with their endpoints. Start with **Arrange Selection** to make the view easier to read.
## 5. Operational Process

1. Select `Toy abandoned in play area`, then choose **Operational Process → Create an Operational Process** from the context menu. Name it `Play process`. It links `Play with toy` to `Return toy to storage`, a step shared by both scenarios. Check that the diagram highlights the activities and the explorer lists the process under the root activity.
2. This process is an acyclic part of the flow with one end. Keep the two alternative paths separate instead of selecting them as if they were one straight sequence.

## 6. Operational Architecture

Clone `Activities for Parent Teaches Scenario` as `[OAB] Operational Architecture`. Compact the layout without moving activities between actors. Invoke **Show/Hide** on the background and make `Toy moved to play area` visible again. Add `Play process` with **Operational Processes**.

**Before moving on:** check for two human actors, both additional entities if you are following the train example, four allocated activities, four interactions, two scenarios under the same capability, and one process. The overview should show all four interactions and which actor performs each activity. Save before starting the transitions in the [next chapter](03-system-analysis.html).

[Original figures for this chapter](historical-figures.html#archive-operationalanalysis)
