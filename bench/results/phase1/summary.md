# Résultats — phase 1

Mesures locales avec **trafilatura uniquement** pour l’extraction. Aucun appel à un modèle d’IA.

- Commande : `/home/user/.venv/bin/python bench/phase1.py --runs 3`
- Python : `3.13.18`
- trafilatura : `2.4.0`
- tiktoken : `0.14.0` (encodage `cl100k_base`, comptage local)
- Docker utilisable : `false` — CLI Docker introuvable dans l'environnement
- Jina Reader : **non mesuré** en phase 1.

## Mesures A à D

| Fixture | Entrée | Requises présentes | Manquantes attendues | Manquantes inattendues | Bruit présent | Octets sortie/entrée | Tokens sortie/entrée | Médiane ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| article | complete | 8/8 | 0 | 0 | 0 | 470/1153 | 127/354 | 1.316 |
| article | degraded | 6/8 | 2 | 0 | 0 | 364/974 | 95/293 | 1.043 |
| documentation | complete | 8/8 | 0 | 0 | 0 | 544/1239 | 150/374 | 1.624 |
| documentation | degraded | 6/8 | 2 | 0 | 0 | 423/1023 | 115/304 | 1.327 |
| product | complete | 5/5 | 0 | 0 | 1 | 173/1125 | 56/356 | 1.468 |
| minimal | complete | 2/2 | 0 | 0 | 1 | 61/328 | 18/106 | 0.886 |
| javascript | complete | 3/3 | 0 | 0 | 1 | 124/902 | 34/237 | 1.163 |

Les « manquantes attendues » sont les blocs volontairement retirés des entrées dégradées. Les « manquantes inattendues » sont les autres unités requises absentes de la sortie.

## Témoins de dégradation

| Fixture | Avertissement d’une ligne : octets/tokens | Bloc de provenance : octets/tokens | Mêmes champs actionnables |
|---|---:|---:|---|
| article | 201/51 | 565/206 | oui |
| documentation | 208/46 | 564/197 | oui |

Ces tailles ne mesurent pas l’utilité pour un agent : la mesure E reste réservée à la phase 2.

## Limites

- Cinq fixtures synthétiques et un seul moteur : résultat indicatif, pas statistique.
- Les tokens `cl100k_base` sont une convention de mesure, pas un comptage universel pour tous les modèles.
- Le contenu navigateur de la fixture JavaScript n’est pas mesuré par le moteur statique.
- Jina Reader reste **non mesuré**.
