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
## Dépannage

Si le port par défaut est occupé, choisir un autre port local.

`python -m exemple_serveur --port 8080`

---
AVERTISSEMENT : l’extraction automatique peut être incomplète ; certaines sections ou informations de la page source peuvent ne pas apparaître dans le texte fourni.
