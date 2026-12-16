---
permalink: /capella/toycatapult-tutorial/03-system-analysis.html
layout: page
lang: en
title: "03. System Analysis"
share: false
---

Original tutorial: **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation: Cédric Brun.

[Tutorial contents](./)

![The two functional chains from the Capella replay](images/34-sdfb-deux-chaines.jpg)

*Screenshot from Cédric Brun’s replay in a newer version of Capella.*

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113711im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgSystemAnalysis/68.PNG)

[Archived original chapter](https://web.archive.org/web/20250826113704/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/SystemAnalysis.html) · [Illustrations](illustrations.html) · [Back to Operational Analysis](02-operational-analysis.html)

**Goal.** Define the toy’s boundary, interfaces and observable behavior. Keep the mechanism design out of this phase. The names to enter below come from the authors’ Capella 6.0 project, which resolves places where the archived prose uses different capitalization or competing names.

## 1. Contextual system actors

1. On the **System Analysis** tab of Activity Explorer, choose **Contextually create new System Actors from Operational Entities/Actors**. Select the four operational actors and entities, then click **Apply**. The transition creates `Child`, `Parent`, `Toy` and `Toy Train` as system actors, along with system functions for their allocated operational activities.
2. Select `Parent` in the **Semantic Browser**. Check its realization of the operational actor `Parent` and its allocations to `Demonstrate novel use of toy` and `Return toy to storage`. Use **Select in Project Explorer** on the latter to locate the function under System Functions.
3. Create `[CSA] System Context`. The pre-existing `System` represents the toy under study. Use **Actor Generalization** from `Toy Train` to `Toy`. Create the external actor `Projectile` and apply **Actor Generalization** from it to `Toy` as well. A projectile participates in the scenarios but lies outside the system boundary. Verify both arrows point toward the generic `Toy`.

## 2. Missions and capabilities

Choose **Contextually create new System Capability or Mission from Operational Capability**, choose **System Mission**, select `Entertain Child and Parent`, then click **Apply**. Write a summary that captures safe, enjoyable shared play between a parent and a four-year-old child. Use the Semantic Browser to check the link back to the operational capability.

- Under **Create a new Mission and / or Capability Blank diagram**, choose **Mission Blank** and name the view `[MB] Missions`. Add the existing mission with **Missions** and the two people with **Actors**. Use **Actor Involvement** from the mission to `Child` and then to `Parent`.
- Create `[MCB] Capabilities` as a **Mission Capabilities Blank** view. Add the same mission with **Missions**. Use **Capability** to create `Entertain Child`, `Engage Parent` and `Provide Safety`; use **Capability Exploitation** from the mission to each capability. The palette also allows actor involvement at the capability level, but the original exercise leaves those links out.

## 3. System functions and functional exchanges

### Child Plays

Create `[SAB] Architecture View of Child Plays Scenario`. Keep `System` in the middle, add `Child` on the left and `Projectile` on the right with **Actors**, then stretch the three frames into swimlanes. Show all existing **Allocated Functions** in `Child`. In System Analysis, select the transitioned function `Play with toy` and use **Edit → Delete from Model**. Check that the SA function and its dependent exchanges disappear. Keep `Retrieve toy from storage` and leave the OA activity unchanged.

Add the following with **System Function**. Click inside the appropriate frame to allocate the function at creation:

| Frame | Functions to add |
| --- | --- |
| Child | `Apply energy to toy`; `Stop applying energy to toy`; `Load projectile`; `Issue release command` |
| System | `Store energy`; `Detect energy limit`; `Arm system`; `Hold projectile`; `Detect release command from child`; `Transfer energy to projectile`; `Launch projectile` |
| Projectile | `Rest in toy`; `Fly and land` |

For each connection, choose **Functional Exchange**, select the source, then the target. Name the exchange as indicated:

- `Retrieve toy from storage` → `Apply energy to toy`: `Toy catapult in play area`.
- `Apply energy to toy` → `Store energy`: `Energy from child`.
- `Store energy` → `Detect energy limit`: `Stored energy level`.
- `Detect energy limit` → `Arm system`: `Energy limit reached`.
- `Arm system` → `Stop applying energy to toy`: `System armed`.
- `Stop applying energy to toy` → `Load projectile`: `System armed but unloaded`.
- `Load projectile` → `Rest in toy` and `Load projectile` → `Hold projectile`: name **both distinct exchanges** `Projectile in system`.
- `Load projectile` → `Issue release command` (Child): `System armed and loaded`.
- `Issue release command` (Child) → `Detect release command from child`: `Release command`.
- `Detect release command from child` → `Transfer energy to projectile`: `Catapult disarmed`.
- `Transfer energy to projectile` → `Launch projectile`: `Energy transfer complete`.
- `Launch projectile` → `Fly and land`: `Energy transferred`.

Use **Rectilinear Style Routing** and arrange the three swimlanes. Verify the 13 exchange endpoints and all allocations. The layout suggests the flow; an Exchange Scenario will specify its order.

### Parent Teaches

Clone the previous diagram and name the copy `[SAB] Architecture View of Parent Teaches Scenario`. Add `Parent` between `Child` and `System` and `Toy Train` at the far right. Enlarge the frames if needed. Create `Position catapult beside toy train track` and `Start toy train` inside `Parent`; `Travel around track` and `Issue release command` inside `Toy Train`; and `Detect release command from toy train` inside `System`. In this diagram only, hide the child-specific `Issue release command` and `Detect release command from child`. This scenario calls for a second trigger source without deciding how either trigger operates.

Add the six links in the train branch:

- `Load projectile` → `Position catapult beside toy train track`: `System armed and loaded`.
- `Position catapult beside toy train track` → `Start toy train`: `Catapult in position`.
- `Start toy train` → `Travel around track`: `Start train command`.
- `Travel around track` → `Issue release command` (Toy Train): `Catapult encountered beside track`.
- `Issue release command` (Toy Train) → `Detect release command from toy train`: `Release command from toy train`.
- `Detect release command from toy train` → `Transfer energy to projectile`: `Catapult disarmed`.

There are now two functions named `Issue release command`. Check the allocating actor before choosing an endpoint.

### Child Launches Pet: a misuse scenario

Create `[SAB] Architecture View of Child Launches Pet Scenario`. Add `Child` and create the actor `Pet Gerbil`. This describes a case that the system should prevent. Create `Attempt to load pet gerbil as projectile` in `Child`, `Limit size of projectiles accepted` in `System` and `Escape catapult` in `Pet Gerbil`. Connect the attempted loading to the limiting function with `Pet gerbil`. Connect the limiting function to `Escape catapult` with `Catapult access denied`. Leave the physical design unspecified.

## Exchange Scenarios

Choose **Create a new Exchange Scenario** and select the corresponding capability. `System` is already on the new diagram. Use **Actors** to insert the remaining lifelines and **Allocated Function** to place their state fragments. Select the **existing exchange** in the message dialog; avoid creating duplicates. For an exchange within one actor, click twice on the same lifeline at the intended height. Adjust the heights of the fragments and use the draggable viewport in **Outline** to navigate long diagrams.

- `[ES] Child Plays Scenario` under `Entertain Child`: arrange `Child`, `System` and `Projectile` left to right. Place the 13 messages from the Child Plays path with their fragments. The two `Projectile in system` messages have different destinations and both precede the release command.
- `[ES] Parent Teaches Scenario` under `Engage Parent`: use the six exchanges of the train branch. The fragments begin with `Load projectile`, run through positioning, starting and moving the train, then its command and detection, and end with `Transfer energy to projectile`. Use **Create a Note** to show where this path starts and ends relative to the Child Plays scenario.
- `[ES] Child Launches Pet Scenario` under `Provide Safety`: add the three lifelines, allocate their three fragments, and place both misuse messages. The attempt goes to the system; its response goes to `Pet Gerbil`.

## 4. Functional Chain

Create a **Functional Dataflow Blank** named `[SDFB] Root System Function - Chains`. Use **Functions** to add the nominal functions, leaving out the three misuse functions and `Demonstrate novel use of toy` and `Return toy to storage`. Use **Arrange Selection**, then move blocks to distinguish the two paths. The Outline viewport, zoom, and rectangular selection are useful for arranging groups.

Select the continuous exchanges from `Retrieve toy from storage` to `Fly and land` through `Detect release command from child`, omitting the side branches to `Rest in toy` and `Hold projectile`. Right-click a selected exchange and choose **Functional Chain → Create a Functional Chain**. Name it `Single Shot Functional Chain`. Repeat using the path through `Detect release command from toy train`, substituting the six train exchanges for the child-trigger branch. Name it `Train Shot Functional Chain`. If the menu command is absent, recheck for missing links or unrelated side branches.

## 5. System Function Breakdown

Create `[SFBD] Root System Function - Breakdown`. Separate actor-allocated functions from system-allocated ones visually. Create four higher-level functions with **System Function**. Apply **Contained In** from each child to the corresponding group:

- `Arm`: `Store energy`, `Detect energy limit`, `Arm system`.
- `Load`: `Limit size of projectiles accepted`, `Hold projectile`.
- `Fire`: `Detect release command from child`, `Detect release command from toy train`.
- `Launch`: `Transfer energy to projectile`, `Launch projectile`.

Check the nesting in Project Explorer. These groups let the final architecture present the capability at a higher level than the scenario views.

## 6. System Architecture

Create `[SAB] Toy Catapult System`. Center and enlarge `System`. Add all concrete actors, leaving out the generic `Toy`. Use **Allocated Functions** separately in each frame:

- `Pet Gerbil` and `Projectile`: show all their functions.
- `Parent`: show all except `Demonstrate novel use of toy`.
- `Toy Train` and `Child`: show all their functions.
- `System`: show `Arm`, `Load`, `Fire` and `Launch`. Dotted outlines distinguish the aggregate functions in this diagram.

If needed, select a reference block last and use **Make height and width same size**. Use **Distribute Gaps Vertically** and **Align Left** to tidy groups. Reposition ports and label positions and apply **Rectilinear Style Routing** to a selection of connectors as needed, without changing exchange endpoints. Create `Toy abandoned in play area` from `Fly and land` to `Return toy to storage`, which would otherwise remain isolated.

Clone the view twice as `Toy Catapult System Single Shot Chain` and `Toy Catapult System Train Shot Chain`. Use **Functional Chains** to highlight the corresponding chain in each clone. Check that the views identify the proper trigger path and keep the two commands distinct.

**Final check.** The model has one mission linked to Operational Analysis, three capabilities, three scenarios with 13, 6 and 2 messages, two functional chains, and four system function groups. The archived model also retains `Toy transferred to parent` from the OA transition. The final architecture does not have to display every transitioned exchange. Block and port positions are illustrative; the reference model can be used to compare contents and relationships.

[Original figures for this chapter](historical-figures.html#archive-systemanalysis)
