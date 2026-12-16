---
permalink: /capella/toycatapult-tutorial/04-logical-architecture.html
layout: page
lang: en
title: "04. Logical architecture: inside the system"
share: false
---

Original tutorial by **Uğur Arıkan and Peter Jackson**, Singapore University of Technology and Design (Capella 6.0). Adaptation by Cédric Brun.

[Tutorial contents](./)

![Diagram from the Capella walkthrough](images/41-la-lcbd-quatre-composants.jpg)

*Screenshot from Cédric Brun’s walkthrough on a later version of Capella.*

[See the authors’ Capella 6.0 screenshot](https://web.archive.org/web/20250826113652im_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/ImgLogicalArchitecture/6.PNG)

![State machine from the walkthrough](images/52-la-msm-verifie.jpg)

[Archived original chapter](https://web.archive.org/web/20250826113652/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/LogicalArchitecture.html) · [Illustrations](illustrations.html) · [Previous chapter](03-system-analysis.html)

During System Analysis (SA), you look at the system from the outside. In Logical Architecture (LA), assign responsibilities to components and check that their exchanges support both scenarios. At this stage, the model leaves the hardware and technology choices open.

## Assign responsibilities

You could group tightly coupled elements, start from major functions, or divide work along team boundaries. Here, use the system functions `Arm`, `Load`, `Fire` and `Launch` to identify four components:

| Component | Responsibility |
|---|---|
| `Energy Storage` | Store energy and release it when needed. |
| `Projectile Containment` | Keep the projectile in place until launch. |
| `Lock and Release` | Handle arming and release commands. |
| `Launch` | Transfer energy to the projectile and launch it. |

## Transition the SA elements

1. In the Activity Explorer’s **Logical Architecture** tab, run **Perform an automated transition of System Actors**, click **Apply**, and confirm. Look for `Child`, `Parent`, `Projectile` and `Toy Train` under **ToyCatapult.aird → ToyCatapult → Logical Architecture → Structure**. Transitions can also bring across existing functions, exchanges and allocations. For example, select `Escape catapult` under **Logical Functions → Root Logical Function**. In the **Semantic Browser**, check that it is allocated to `Pet gerbil` and realizes the corresponding system function.
2. In LA, look for `Detect energy limit` under `Arm` and `Transfer energy to projectile` under `Launch`. If either is missing, find its counterpart under **System Analysis → System Functions → Root System Function** and run **Transitions → Functional Transition → Apply**. Verify the result in LA before moving on; do not make a duplicate by hand.
3. Run **Perform an automated transition of System Analysis Capabilities** and inspect **Logical Architecture → Capabilities**. The logical capabilities will contain your scenarios.

## Build the component structure and the Child Plays swimlanes

1. In the LA Workflow, create an **[LCBD] Logical Component Breakdown**. Hide any automatically added actors from the diagram without deleting them from the model. Use **Logical Component** to create the four components as children of `Logical System`, and save.
2. Create a **Logical Architecture Blank** and name the view `[LAB] Logical Architecture View of Child Plays Scenario`. The Workflow wording can be confusing: use a LAB, not the LCBD from the previous step. With **Actors** and **Components**, show `Child`, `Projectile`, `Logical System` and its four components. Make the blocks wide enough to read the functions and their ports.
3. Use **Manage Functional Allocation** to allocate the following functions. With **Allocated Functions**, show functions already allocated to actors without creating them again.

| Block | Functions to show or allocate |
|---|---|
| `Energy Storage` | `Store energy` |
| `Lock and Release` | `Detect energy limit`, `Arm system`, `Detect release command from child` |
| `Projectile Containment` | `Hold projectile`, `Limit size of projectiles accepted` (hide the latter in the Child Plays view) |
| `Launch` | `Transfer energy to projectile`, `Launch projectile` |
| `Child` | `Apply energy to toy`, `Stop applying energy to toy`, `Load projectile`, `Issue release command` |
| `Projectile` | All available functions for this actor |

4. Add a **Split** in `Energy Storage` (named `Split 20` in the reference model). Move the source port of the existing `Stored energy level` exchange from `Store energy` to `Split`. Leave `Detect energy limit` as its target. With **Logical Function**, create `Abandon toy prematurely` in `Child` and `Release energy` in `Energy Storage`.
5. Add these exchanges with **Functional Exchange**:

| Source | Exchange | Target |
|---|---|---|
| `Store energy` | `Stored energy level` | `Split` |
| `Split` | `System partially armed` | `Abandon toy prematurely` |
| `Abandon toy prematurely` | `System partially armed and abandoned` | `Release energy` |

6. Remove `Limit size of projectiles accepted` using **Delete From Diagram**. Do not remove it from the model. Verify that the normal path still runs through `Detect energy limit` and that the abandonment branch reaches `Release energy` before a shot.

## Make the Parent Teaches variant

Under **Representations per Category → Logical Architecture → Logical Architecture Blank**, run **Clone Diagram** on Child Plays, then **Rename** the new diagram to `[LAB] Logical Architecture View of Parent Teaches Scenario`. In the clone only:

1. Use **Delete From Diagram** to remove Child’s `Issue release command` and the function `Detect release command from child` from the view.
2. Show `Parent` and `Toy train` with **Actors**. Place `Child` and `Parent` on the left of the system, with `Projectile` and `Toy train` on the right.
3. With **Manage Functional Allocation**, verify that `Detect release command from toy train` is allocated to `Lock and Release`. Use **Allocated Functions** to show it in that block. Show `Position catapult beside toy train track` and `Start toy train` in Parent, and `Travel around track` and `Issue release command` in Toy train. Keep Child’s function with the same name in the model, but not in this view.

## Build the functional chains

In Child Plays, select the continuous path of exchanges from `Apply energy to toy` to `Fly and land`, including the section with Split. On that selection, choose **Functional Chain → Create a Functional Chain** and name the chain `Single Shot Functional Chain`. Repeat in Parent Teaches for `Train Shot Functional Chain`. If the menu item does not appear, check that your selection contains connected exchanges rather than just blocks.

The links below come from the reference Capella 6.0 model. Follow the common start, one release branch, and the common finish. This covers the normal shooting sequence; check the abandonment branch separately.

| Source | Exchange | Target |
|---|---|---|
| `Apply energy to toy` | `Energy from child` | `Store energy` |
| `Store energy` | `Stored energy level` | `Split 20` |
| `Split 20` | `Stored energy level` | `Detect energy limit` |
| `Detect energy limit` | `Energy limit reached` | `Arm system` |
| `Arm system` | `System armed` | `Stop applying energy to toy` |
| `Stop applying energy to toy` | `System armed but unloaded` | `Load projectile` |

| Branch | Source | Exchange | Target |
|---|---|---|---|
| Child | `Load projectile` | `System armed and loaded` | `Issue release command` (Child) |
| Child | `Issue release command` (Child) | `Release command` | `Detect release command from child` |
| Train | `Load projectile` | `System armed and loaded` | `Position catapult beside toy train track` |
| Train | `Position catapult beside toy train track` | `Catapult in position` | `Start toy train` |
| Train | `Start toy train` | `Start train command` | `Travel around track` |
| Train | `Travel around track` | `Catapult encountered beside track` | `Issue release command` (Toy train) |
| Train | `Issue release command` (Toy train) | `Release command from toy train` | `Detect release command from toy train` |

| Source | Exchange | Target |
|---|---|---|
| `Detect release command from child` or `Detect release command from toy train` (depending on the branch) | `Catapult disarmed` | `Transfer energy to projectile` |
| `Transfer energy to projectile` | `Energy transfer complete` | `Launch projectile` |
| `Launch projectile` | `Energy transferred` | `Fly and land` |

## Define the system states

From the LA tab, run **[MSM] Create a new Mode State Machine diagram**, choose `Logical System` and open `[MSM] Default Region`. Use **Initial** to add the `Initial` pseudostate and **State** to create the five states in the table. Use **Transition** to draw each arrow from its source to its target. In the transition properties, open **Triggers → …** to link the actual model exchange or function. Renaming the arrow alone does not set the trigger.

| From | To | Trigger |
|---|---|---|
| `Initial` | `Unloaded, stable, unarmed` | None |
| `Unloaded, stable, unarmed` | `Unloaded, unstable, unarmed` | `Energy from child` |
| `Unloaded, unstable, unarmed` | `Unloaded, stable, unarmed` | `System partially armed and abandoned` |
| `Unloaded, unstable, unarmed` | `Unloaded, armed` | `Arm system` |
| `Unloaded, armed` | `Loaded, armed` | `Projectile in system` |
| `Loaded, armed` | `Loaded, unstable, unarmed` | `Catapult disarmed` |
| `Loaded, unstable, unarmed` | `Unloaded, stable, unarmed` | `Energy transferred` |

The short loop describes an abandoned attempt that returns to the stable state. To show that a function is available in a particular state, select `Unloaded, stable, unarmed` and associate it with `Store energy` under **Operational Activities / Functions → …**.

## Optional scenario: abandonment before arming

1. Create an **[ES] Exchange Scenario**, attach it to the `Provide Safety` capability (as named in the reference model), and call it `[ES] Child Abandons Toy Prematurely Scenario`.
2. With **Actors**, place `Child` on the left. With **Components**, place `Energy Storage` in the middle and `Logical System` on the right.
3. With **Allocated Function**, place `Retrieve toy from storage`, `Apply energy to toy` and `Abandon toy prematurely` on Child, and `Store energy`, `Split 20` and `Release energy` on Energy Storage. Use **Functional Exchange** to connect the fragments with the following existing exchanges:

| Exchange | From | To |
|---|---|---|
| `Toy catapult in play area` | `Retrieve toy from storage` | `Apply energy to toy` (same lifeline) |
| `Energy from child` | `Apply energy to toy` | `Store energy` |
| `Stored energy level` | `Store energy` | `Split 20` |
| `System partially armed` | `Split 20` | `Abandon toy prematurely` |
| `System partially armed and abandoned` | `Abandon toy prematurely` | `Release energy` |

4. With **Involved State / Mode**, mark `Unloaded, stable, unarmed`, then `Unloaded, unstable, unarmed`, then `Unloaded, stable, unarmed` on the Logical System lifeline. Check that the scenario does not launch a projectile.

## Finish the overview

Clone the Parent Teaches LAB as `[LAB] Logical Architecture Final`. Show the relevant functions hidden in the scenario views and arrange the components, actors and ports. Make two clones, `[LAB] Logical Architecture Single Shot Chain` and `[LAB] Logical Architecture Train Shot Chain`, and show the corresponding chain in each with **Functional Chains**. Check both release triggers, the return to a stable state, and that hidden elements are still in the model.

[Physical architecture in the IFE example](05-physical-architecture.html)

[Original figures for this chapter](historical-figures.html#archive-logicalarchitecture)
