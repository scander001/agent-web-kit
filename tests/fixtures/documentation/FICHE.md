# Fiche — Documentation avec code

- **Type :** documentation technique synthétique en français.
- **Licence :** MIT.
- **Entrée complète :** `source.html`.
- **Entrée dégradée :** `degraded.html`.
- **Mode :** statique, sans réseau.

## À conserver

Les titres, les paragraphes et les commandes situées dans les blocs `pre` et `code`. La navigation et le pied de page doivent être retirés.

Les commandes `exemple_serveur` sont fictives : elles servent uniquement à vérifier la préservation du code et ne doivent pas être exécutées.

## Dégradation connue

La section `#depannage` a été retirée de `degraded.html`. Elle contient le titre « Dépannage » et la commande fictive `python -m exemple_serveur --port 8080`.

L’avertissement attendu est enregistré dans `manifest.json`.

## Empreintes

- `source.html` : `8f292ca41a688955e063e5ca9a730bfb504ef6f977f67b3dd6865dbf9341ea2e`
- `degraded.html` : `bbdf5ed41988757602e60473f81c514473fca9b76421e0877b81a746e8d36fee`
