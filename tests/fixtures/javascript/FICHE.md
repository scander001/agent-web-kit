# Fiche — Contenu ajouté par JavaScript

- **Type :** page synthétique avec script local déterministe.
- **Licence :** MIT.
- **Entrée :** `source.html`.
- **Ressources externes :** aucune.

## Référence statique

Sans exécution de JavaScript, le contenu utile attendu est le titre « Carnet dynamique » et le message « Chargement du carnet… ».

## Référence navigateur

Après exécution du script local, le contenu attendu est :

- « Relevé du matin » ;
- « Le capteur imaginaire indique douze degrés près du ruisseau. ».

Le message de chargement doit avoir disparu.

## Interprétation

La phase 1 utilise uniquement trafilatura en mode statique. Elle ne mesure donc pas le contenu navigateur. La référence navigateur est conservée pour une comparaison ultérieure avec un moteur capable d’exécuter JavaScript. L’absence du contenu dynamique en mode statique est une différence de capacité attendue, pas une erreur à masquer.

## Empreinte

`0948d5e22cc3a475601fe9ed975ec7b1896aea369a4d10bbd65bbf50ee2f9a7e`
