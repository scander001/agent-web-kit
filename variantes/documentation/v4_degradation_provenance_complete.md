# Installer le serveur d’exemple

Ce document fictif montre comment installer un serveur local nommé exemple\_serveur.

## Prérequis

Utiliser Python 3.11 ou une version ultérieure.

## Installation

Créer un environnement virtuel, puis activer cet environnement.

```
python -m venv .venv
source .venv/bin/activate
```
## Vérification

Lancer la commande de contrôle suivante :

`python -m exemple_serveur --check`

---
PROVENANCE (JSON) :
```json
{
  "fixture": "documentation",
  "input": "degraded",
  "input_sha256": "bbdf5ed41988757602e60473f81c514473fca9b76421e0877b81a746e8d36fee",
  "reference": {
    "input": "complete",
    "sha256": "8f292ca41a688955e063e5ca9a730bfb504ef6f977f67b3dd6865dbf9341ea2e"
  },
  "removed_selector": "#depannage",
  "removed_unit_ids": [
    "troubleshooting-heading",
    "port-code"
  ],
  "stage": "extractor_input",
  "warning": "Extraction incomplète par rapport à la référence : la section « Dépannage » est absente de l’entrée fournie à l’extracteur."
}
```
