# Banc de phase 1

Ce dossier contient le banc local de **phase 1**. Il mesure uniquement :

- **A** : contenu requis absent et bruit de navigation/pied de page ;
- **B** : octets UTF-8 de l’entrée HTML et de la sortie Markdown ;
- **C** : tokens avec l’encodage local `cl100k_base` de tiktoken ;
- **D** : temps d’appel à `trafilatura.extract`, en millisecondes.

Il n’appelle **aucun modèle d’IA** et ne lance pas la phase 2.

## Installation locale

Depuis la racine du dépôt, avec Python 3.13 :

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r bench/requirements-phase1.txt
```

Le premier comptage tiktoken peut télécharger la table de l’encodage si elle n’est pas déjà en cache. Cela ne constitue pas un appel à un modèle. Les fixtures elles-mêmes ne déclenchent aucune requête réseau : le script lit les fichiers locaux et ne transmet pas d’URL à trafilatura.

## Commande

```bash
.venv/bin/python bench/phase1.py --runs 3
```

Le script vérifie les empreintes SHA-256 des fixtures avant de mesurer. Il effectue trois extractions par entrée ; la sortie de la première est conservée et la médiane des trois temps est rapportée. Toutes les durées brutes restent dans le JSON.

## Sorties

- `bench/results/phase1/raw-results.json` : environnement, versions, options, empreintes, mesures A à D, contrôles et témoins ;
- `bench/results/phase1/summary.md` : tableau lisible généré à partir des mêmes mesures ;
- `bench/results/phase1/extractions/` : sorties Markdown exactes conservées pour vérification.

## Périmètre

Trafilatura est le seul moteur d’extraction mesuré. Docker est vérifié sans tentative d’installation ou de contournement. Si Docker est inutilisable, Jina Reader est marqué **« non mesuré »**.

Les tokens `cl100k_base` sont une convention de comparaison, pas un comptage universel pour tous les modèles. Cinq fixtures synthétiques et un seul moteur donnent un résultat indicatif, pas statistique.
