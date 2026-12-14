---
layout: post
title: "Développer des extensions et des intégrations avec l’IA : comment s’y prendre ?"
draft: true
categories:
  - modeling
tags:
  - obeo
  - ai
  - capella
  - sirius-web
permalink: /modeling/developper-des-extensions-et-des-integrations-avec-lia-comment-sy-prendre/
lang: fr
translation_en: /modeling/developing-extensions-and-integrations-with-ai-how-to-get-it-right/
excerpt: "Discover how to combine AI-assisted development and Obeo's expertise to build reliable, maintainable extensions and integrations for modeling tools."
---

Au cours de l’année écoulée, j’ai contribué à plusieurs projets open source que j’utilise au quotidien, dont certains reposent sur des écosystèmes techniques que je connaissais assez peu. Ce qui m’a frappé, c’est à quel point il est devenu plus facile de contribuer à ces projets.

« Tout est possible », certes, mais se familiariser avec une base de code, comprendre son architecture et les orientations du projet, mettre en place un environnement de développement et déterminer comment implémenter une fonctionnalité représentaient jusqu’ici un investissement conséquent. Bien souvent supérieur à celui que j’étais prêt à consentir pour une amélioration relativement mineure.

**Mais les agents IA changent profondément la donne.**

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/ai-assisted-code-developer.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/ai-assisted-code-developer.png" alt="AI-assisted code developer">
  </a>
</figure>

L’une des promesses originelles du logiciel [open source](https://www.obeosoft.com/fr/societe/open-source/) est de permettre à chacun de se l’approprier. Si quelque chose ne répond pas tout à fait à vos besoins, vous avez la liberté d’adapter le code. **J’ai le sentiment que cette promesse n’a jamais été aussi concrète**.

Dans le même temps, je me retrouve de l’autre côté de cette transformation. En tant que dirigeant d’une entreprise qui participe au développement et à la maintenance de plusieurs technologies open source nécessitant un niveau d’expertise assez élevé, je dois avouer que je ne me réjouis pas particulièrement à l’idée de recevoir un flot de *pull requests* générées par l’IA !

Et ce n’est pas nécessairement une question de qualité des contributions. Même une très bonne contribution demande du temps et de l’attention de la part de mainteneurs expérimentés. S’inscrit-elle dans l’architecture globale ? Est-elle cohérente avec la direction dans laquelle nous souhaitons faire évoluer le projet ? Quelles sont ses implications pour les autres utilisateurs ? Sommes-nous prêts à en assurer la maintenance dans les années à venir ?

Si l’IA réduit considérablement le coût de production du code, le coût de ces prises de décision ne diminue pas au même rythme.

## De nouvelles opportunités pour étendre nos technologies de modélisation

Chez Obeo, l’extensibilité a toujours été au cœur des technologies que nous développons. Que vous utilisiez [Capella](https://mbse-capella.org/) ou [SysON](https://mbse-syson.org/) pour l’ingénierie système basée sur les modèles (MBSE), [Obeo SmartEA](https://www.obeosoft.com/fr/produits/smartea-fr/) pour l’Architecture d’Entreprise, ou [Sirius](https://eclipse.dev/sirius/sirius-web.html) pour créer vos propres applications de modélisation métier, la possibilité d’adapter ces technologies à vos pratiques d’ingénierie fait partie intégrante de leur ADN.

L’IA rend cette perspective encore plus intéressante. Des intégrations dont le coût était auparavant difficile à justifier, des extensions envisagées depuis des années ou des idées jamais explorées faute de ressources de développement sont désormais à portée de main.

Nous vivons nous-mêmes cette transformation chez Obeo. Au cours de l’année écoulée, nous avons progressivement intégré l’IA dans nos pratiques d’ingénierie et adapté en conséquence notre façon de travailler.

Nous avons vu des agents proposer de très bonnes implémentations. Pourtant, lors des revues de code, nous identifions régulièrement des choses que nous aurions faites différemment.

Et cette distinction est importante : **faire fonctionner une solution et développer une solution dont on est prêt à assumer la responsabilité et la maintenance pendant des années sont deux objectifs bien différents**.

## Les pièges à éviter

Le code source, la documentation, les tests et les exemples accessibles publiquement fournissent aux agents IA une quantité considérable de connaissances sur nos technologies. Mais ces ressources ne reflètent pas nécessairement tout ce que nous avons appris au fil des années en développant ces technologies et en les déployant dans des environnements industriels.

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/resources-available-to-ai.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/resources-available-to-ai.png" alt="Resources available to AI">
  </a>
</figure>

Cette expertise fait notamment la différence dans les situations suivantes :

### Comprendre ce que la plateforme propose déjà

Nous avons vu des agents identifier exactement le bon mécanisme pour répondre à un besoin. Nous les avons aussi vus aller étonnamment loin dans la mauvaise direction, en implémentant une fonctionnalité déjà proposée par la plateforme ou en construisant une solution complexe alors qu’il en existe une beaucoup plus simple.

Avec l’IA, il est particulièrement facile de produire une quantité importante de code avant de réaliser qu’aucune ligne de ce code n’était réellement nécessaire.

Au démarrage d’un projet d’extension ou d’intégration, je consacrerais donc du temps à explorer les capacités de la plateforme et à questionner la pertinence de l’approche technique proposée avant de me lancer dans l’implémentation.

### Faire des choix techniques qui résistent à l’épreuve du temps

Toutes les API qu’un agent découvre dans une base de code ne sont pas destinées à être utilisées par des extensions. Certaines relèvent de mécanismes internes d’implémentation que nous peuvent être amenés à faire évoluer au cours de la vie du projet.

Une implémentation qui s’appuie sur ces API peut parfaitement fonctionner aujourd’hui. Les difficultés apparaîtront lors du passage à une nouvelle version de la technologie sous-jacente. Savoir quels mécanismes d’extension sont officiellement pris en charge peut éviter des efforts considérables tout au long du cycle de vie d’un projet.

### Passer du prototype à un usage industriel

Une implémentation qui parcourt l’intégralité d’un modèle à chaque opération peut parfaitement fonctionner lors d’une démonstration. Avec plusieurs centaines de milliers d’éléments de modèle, la situation peut être très différente.

L’IA peut certainement aider à relever ces défis, mais encore faut-il lui fournir le contexte pertinent, des modèles représentatifs, des scénarios d’utilisation réalistes et des mécanismes de validation adaptés.

## L’évolution de l’équation économique de la qualité logicielle

Il existe un autre aspect du développement assisté par l’IA que je trouve particulièrement intéressant et qui, à mon avis, mérite davantage d’attention.

Nous avons toujours connu la valeur d’une bonne couverture de tests, de contrôles qualité automatisés, d’une documentation complète et de règles d’architecture explicites.

Mais la mise en place de tous ces mécanismes a un coût. En tant qu’éditeur logiciel, il faut constamment arbitrer entre les investissements dans ces mécanismes et le développement de nouvelles fonctionnalités. Parfois, le retour sur investissement était difficile à justifier.

L’IA agit sur les deux termes de cette équation.

**Premièrement, le coût de mise en place de ces mécanismes diminue considérablement**. Développer des tests supplémentaires, mettre en place des contrôles automatisés ou améliorer la documentation demande beaucoup moins d’efforts qu’auparavant.

**Deuxièmement, la valeur de ces investissements augmente**. Les agents IA peuvent systématiquement s’appuyer sur les pratiques documentées, exécuter des contrôles automatisés et exploiter leurs résultats pour corriger leurs implémentations avant même qu’un développeur ne les examine.

Lorsque nous identifions un problème récurrent lors des revues de code, il est pertinent de nous demander si nous pourrions transformer cette connaissance technique en un contrôle automatisé, un test ou une consigne explicite. Cela crée une boucle de rétroaction intéressante : notre expertise rend les agents plus efficaces, et le travail avec ces agents nous encourage à mieux formaliser cette expertise.

Pour revenir à mes préoccupations concernant les contributions open source, je vois dans ces investissements une partie de la réponse. En tant que fournisseurs de technologies, nous avons la responsabilité de rendre nos technologies plus faciles à comprendre et à étendre, aussi bien pour les développeurs que pour leurs agents. En explicitant nos pratiques d’ingénierie et en automatisant leur validation, nous pouvons consacrer davantage d’attention aux décisions qui nécessitent réellement notre expertise. À terme, cela devrait nous permettre d’accueillir davantage de contributions, et non moins.

En définitive, lorsque nous livrons un logiciel à nos clients, le fait que l’IA ait contribué à son développement ne change rien à notre responsabilité quant à sa qualité.

## Tirer davantage parti de l’IA grâce à l’expertise d’Obeo

Je m’attends à voir émerger une nouvelle catégorie d’utilisateurs qui développeront leurs propres extensions et intégrations à l’aide de l’IA. Par exemple, des organisations de plus petite taille, soumises à moins de contraintes réglementaires. Je considère cela comme une évolution très positive, car elle favorise une adoption plus large de nos technologies, facilite leur passage vers un marché plus large et représente donc davantage de clients potentiels.

Cela changera certainement la nature de certaines des prestations que nous proposons. Dans certains cas, nos clients pourront réaliser eux-mêmes ce qu’ils nous auraient auparavant demandé de développer. Dans d’autres, nos équipes seront en mesure de livrer des solutions beaucoup plus ambitieuses.

Chez Obeo, les développeurs de nos produits connaissent les raisons qui motivent les choix d’architecture, les usages prévus des mécanismes d’extension et les orientations futures de nos technologies. Nos consultants complètent cette connaissance par des années d’expérience dans la résolution de problématiques d’ingénierie spécifiques à des environnements industriels.

Associer cette expertise au développement assisté par l’IA nous permet de vous accompagner de différentes manières :

- **Avant de démarrer un développement** : étudier la faisabilité de votre projet, identifier les fonctionnalités existantes et définir l’approche technique la plus adaptée.
- **Si vous disposez déjà d’un prototype fonctionnel** : examiner votre implémentation, évaluer vos choix d’architecture et identifier les problèmes potentiels avant un déploiement à plus grande échelle.
- **Si votre équipe développe ses propres extensions avec l’IA** : bénéficier d’un accompagnement technique régulier, d’une expertise spécifique à la plateforme et de revues ciblées, afin d’aider votre équipe à prendre les bonnes décisions d’ingénierie tout en conservant la maîtrise du développement.
- **Si vous avez un projet de développement ambitieux** : vous appuyer sur nos équipes d’ingénierie, leur expertise et leur propre utilisation de l’IA pour concevoir, implémenter et livrer votre solution.
- **Si vous assurez la maintenance d’extensions existantes** : vous aider à les moderniser, à gérer leur dette technique et à les préparer aux futures versions des technologies sous-jacentes.

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/development-process-with-ai-and-obeo.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/development-process-with-ai-and-obeo.png" alt="Development process with AI and Obeo">
  </a>
</figure>

Vous n’avez pas nécessairement besoin d’externaliser vos développements pour bénéficier de notre expertise. **Quelques sessions de travail avec nos experts, au bon moment dans un projet, peuvent faire une différence significative dans ce que votre équipe sera ensuite capable de réaliser.**

## Qu’aimeriez-vous développer ?

Peut-être y a-t-il une intégration que vous souhaitez développer depuis des années, une fonctionnalité de modélisation spécifique que vous aimeriez introduire, ou un prototype généré par l’IA que vous cherchez à transformer en une solution industrielle pérenne. Le moment est peut-être particulièrement propice pour reconsidérer certaines de ces idées.

Si vous envisagez de développer une extension ou une intégration avec Capella, SysON, Sirius ou Obeo SmartEA, [contactez-nous](https://www.obeosoft.com/fr/contact-fr/), même si votre projet en est encore au stade expérimental. Nous serions intéressés de comprendre ce que vous cherchez à réaliser et d’explorer avec vous la manière dont nous pourrions vous accompagner.
