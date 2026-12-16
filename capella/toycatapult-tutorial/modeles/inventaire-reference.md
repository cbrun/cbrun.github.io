---
permalink: /capella/toycatapult-tutorial/modeles/inventaire-reference.html
layout: page
author: toycatapult
lang: en
title: "Original ToyCatapult project inventory"
share: false
---

[Tutorial contents](../) · [Original ZIP](https://web.archive.org/web/20250829154459id_/https://gettingdesignright.com/GDR-Educate/Capella_Tutorial_v6_0/Downloads/ToyCatapultExport.zip)

Inventory extracted from the original project archive by Uğur Arıkan and Peter Jackson. This is the final model, not the replay or a construction sequence. Names and links do not specify diagram layout. An unresolved endpoint is shown as ‘—’.

## Representations (30)

- [LCBD] Logical System Breakdown
- [LAB] Logical Architecture View of Child Plays Scenario
- [LAB] Logical Architecture View of Parent Teaches Scenario
- [LAB] Logical Architecture Final
- [LAB] Logical Architecture Single Shot Chain
- [LAB] Logical Architecture Train Shot Chain
- [ES] Child Plays Scenario
- [ES] Parent Teaches Scenario
- [ES] Child Launches Pet Scenario
- [MSM] Default Region
- [ES] Child Abandons Toy Prematurely Scenario
- [OEBD] Operational Entities
- [OCB] Operational Capabilities
- [OAB] Activities for Child Plays Scenario
- [OES] Child Plays with Toy
- [OAB] Activities for Parent Teaches Scenario
- [OES] Parent Teaches Child
- [OAIB] Root Operational Activity
- [OAB] Operational Architecture
- [CSA] System Context
- [MB] Missions
- [MCB] Capabilities
- [SAB] Architecture View of Child Plays Scenario
- [SAB] Architecture View of Parent Teaches Scenario.
- [SAB] Architecture View of Child Launches Pet Scenario
- [SDFB] Root System Function - Chains
- [SFBD] Root System Function - Breakdown
- [SAB] Toy Catapult System
- [SAB] Toy Catapult System Single Shot Chain
- [SAB] Toy Catapult System Train Shot Chain

## OA

### Functions and activities

- Root Operational Activity
- Retrieve toy from storage
- Play with toy
- Return toy to storage
- Demonstrate novel use of toy

### Exchanges

| Exchange | Source | Target |
| --- | --- | --- |
| Toy moved to play area | Retrieve toy from storage | Play with toy |
| Toy abandoned in play area | Play with toy | Return toy to storage |
| Toy transferred to parent | Retrieve toy from storage | Demonstrate novel use of toy |
| Toy transferred to child | Demonstrate novel use of toy | Play with toy |

## SA

### Functions and activities

- Root System Function
- Retrieve toy from storage
- Return toy to storage
- Demonstrate novel use of toy
- Apply energy to toy
- Stop applying energy to toy
- Load projectile
- Rest in toy
- Issue release command
- Fly and land
- Position catapult beside toy train track
- Start toy train
- Travel around track
- Issue release command
- Attempt to load pet gerbil as projectile
- Escape catapult
- Arm
- Store energy
- Detect energy limit
- Arm system
- Load
- Limit size of projectiles accepted
- Hold projectile
- Fire
- Detect release command from child
- Detect release command from toy train
- Launch
- Transfer energy to projectile
- Launch projectile

### Exchanges

| Exchange | Source | Target |
| --- | --- | --- |
| Stored energy level | Store energy | Detect energy limit |
| Energy limit reached | Detect energy limit | Arm system |
| Energy transfer complete | Transfer energy to projectile | Launch projectile |
| Toy transferred to parent | Retrieve toy from storage | Demonstrate novel use of toy |
| Toy catapult in play area | Retrieve toy from storage | Apply energy to toy |
| Energy from child | Apply energy to toy | Store energy |
| System armed but unloaded | Stop applying energy to toy | Load projectile |
| Projectile in system | Load projectile | Rest in toy |
| Projectile in system | Load projectile | Hold projectile |
| System armed and loaded | Load projectile | Issue release command |
| Release command | Issue release command | Detect release command from child |
| Catapult disarmed | Detect release command from child | Transfer energy to projectile |
| Energy transferred | Launch projectile | Fly and land |
| System armed and loaded | Load projectile | Position catapult beside toy train track |
| Catapult in position | Position catapult beside toy train track | Start toy train |
| Start train command | Start toy train | Travel around track |
| Catapult encountered beside track | Travel around track | Issue release command |
| Release command from toy train | Issue release command | Detect release command from toy train |
| Catapult disarmed | Detect release command from toy train | Transfer energy to projectile |
| Pet gerbil | Attempt to load pet gerbil as projectile | Limit size of projectiles accepted |
| Catapult access denied | Limit size of projectiles accepted | Escape catapult |
| System armed | Arm system | Stop applying energy to toy |
| Toy abandoned in play area | Fly and land | Return toy to storage |

## LA

### Functions and activities

- Root Logical Function
- Retrieve toy from storage
- Return toy to storage
- Demonstrate novel use of toy
- Apply energy to toy
- Stop applying energy to toy
- Load projectile
- Rest in toy
- Issue release command
- Fly and land
- Position catapult beside toy train track
- Start toy train
- Travel around track
- Issue release command
- Attempt to load pet gerbil as projectile
- Escape catapult
- Arm
- Store energy
- Detect energy limit
- Arm system
- Load
- Limit size of projectiles accepted
- Hold projectile
- Fire
- Detect release command from child
- Detect release command from toy train
- Launch
- Transfer energy to projectile
- Launch projectile
- Split 20
- Abandon toy prematurely
- Release energy

### Exchanges

| Exchange | Source | Target |
| --- | --- | --- |
| Energy limit reached | Detect energy limit | Arm system |
| Energy transfer complete | Transfer energy to projectile | Launch projectile |
| Toy transferred to parent | Retrieve toy from storage | Demonstrate novel use of toy |
| Toy catapult in play area | Retrieve toy from storage | Apply energy to toy |
| Energy from child | Apply energy to toy | Store energy |
| System armed but unloaded | Stop applying energy to toy | Load projectile |
| Projectile in system | Load projectile | Rest in toy |
| Projectile in system | Load projectile | Hold projectile |
| System armed and loaded | Load projectile | Issue release command |
| Release command | Issue release command | Detect release command from child |
| Pet gerbil | Attempt to load pet gerbil as projectile | Limit size of projectiles accepted |
| Catapult access denied | Limit size of projectiles accepted | Escape catapult |
| System armed | Arm system | Stop applying energy to toy |
| Catapult in position | Position catapult beside toy train track | Start toy train |
| Start train command | Start toy train | Travel around track |
| Catapult encountered beside track | Travel around track | Issue release command |
| Release command from toy train | Issue release command | Detect release command from toy train |
| System armed and loaded | Load projectile | Position catapult beside toy train track |
| Energy transferred | Launch projectile | Fly and land |
| Toy abandoned in play area | Fly and land | Return toy to storage |
| Catapult disarmed | Detect release command from child | Transfer energy to projectile |
| Catapult disarmed | Detect release command from toy train | Transfer energy to projectile |
| Stored energy level | Split 20 | Detect energy limit |
| Stored energy level | Store energy | Split 20 |
| System partially armed | Split 20 | Abandon toy prematurely |
| System partially armed and abandoned | Abandon toy prematurely | Release energy |

## PA

### Functions and activities

- Root Physical Function

### Exchanges

None in the reference model.
