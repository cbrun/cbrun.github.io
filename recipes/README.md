# Carnet de recettes

Chaque plat est défini dans `nom-du-plat.cook` et illustré par
`nom-du-plat.webp`. Le fichier Cooklang est la source de référence ; ne pas
modifier le HTML généré.

Les temps sont exprimés en minutes. Les calories par portion sont des
estimations ; l’accompagnement est inclus seulement si la recette le précise.
La date correspond à la dernière réalisation attestée. Les variantes
simplement suggérées ne sont pas présentées comme testées.

## Vérifier et prévisualiser

Avec [CookCLI 0.43.0](https://github.com/cooklang/cookcli/releases/tag/v0.43.0),
depuis la racine du dépôt :

```sh
cook doctor validate --strict --base-path recipes
cook build web --base-path recipes --lang fr-FR /tmp/carnet-recettes
```

Ouvrir `/tmp/carnet-recettes/index.html`. La CI génère la même rubrique à
`/recipes/` dans le site Jekyll ; une PR vérifie le build sans déployer.
La recherche couvre le nom, les ingrédients et les étiquettes. Les filtres
donnent notamment accès aux saisons, à la difficulté et aux tranches de calories.
Les illustrations sont des mises en scène, pas des photos des réalisations.
