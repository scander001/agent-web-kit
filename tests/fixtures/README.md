# Fixtures synthétiques locales

Toutes les fixtures de ce dossier sont **synthétiques**, créées pour agent-web-kit et placées sous la licence MIT du projet. Elles ne contiennent aucune donnée personnelle, aucun secret et aucune ressource externe.

Chaque sous-dossier contient :

- `source.html` : entrée HTML de référence ;
- `manifest.json` : description lisible par le banc ;
- `FICHE.md` : explication destinée aux humains ;
- éventuellement `degraded.html` : entrée volontairement dégradée, documentée dans le manifest.

Les URLs en `.invalid` sont volontairement non résolubles. Aucune fixture ne doit déclencher de requête réseau pendant la phase 1.

## Index

- `article/` : article court avec titres, liste, citation et section dégradée ;
- `documentation/` : documentation avec blocs de code et section dégradée ;
- `product/` : produit visible et JSON-LD Schema.org ;
- `minimal/` : page presque vide ;
- `javascript/` : contenu ajouté après exécution d’un script local.
