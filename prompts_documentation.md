# Prompts à copier — Lot 2 — Documentation

**Préparation manuelle ; aucun appel de modèle ni aucune réponse générée.**

## Consignes d’exécution manuelle

1. Ouvrir une **nouvelle conversation pour chaque prompt** ; ne jamais réutiliser un historique.
2. Désactiver la recherche web, la mémoire et les outils. Si le service ne permet pas de désactiver l’un de ces éléments, le noter dans le journal et ne pas l’utiliser volontairement.
3. Utiliser le **même modèle pour toutes les réponses**. Noter son nom exact et, si le service le fournit, son identifiant/version effectivement utilisé. Un alias dynamique ne garantit pas à lui seul une version constante.
4. Régler la température à **0 si possible** ; noter la valeur utilisée ou « non disponible ».
5. Copier seulement le texte dans le bloc `PROMPT À ENVOYER` ; l’identifiant du bloc sert au journal et ne doit pas être collé au modèle.
6. Coller la réponse brute dans `reponses_aveugles.jsonl` **sans correction, reformulation ni normalisation**.
7. Signaler les réponses vides, coupées ou hors sujet comme **« incident technique »** dans `statut`. Ne pas compléter une réponse coupée et ne pas relancer un appel pour obtenir une meilleure réponse.
8. La notation n’est **pas totalement aveugle** : les avertissements et le contenu peuvent révéler la condition. Les identifiants masquent les noms de variante dans le journal, pas le contenu des prompts.

Chaque prompt représente un appel indépendant. N’inclure aucun autre contexte, réponse de référence ou grille de notation.

---

## Identifiant de journal : `JX98-UBWF`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---

## Identifiant de journal : `Z762-ZM3P`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---

## Identifiant de journal : `K85W-X7F7`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `ZCBY-YS7K`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `RDB4-TKF8`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---

## Identifiant de journal : `CTAW-M8YF`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `CQPZ-HWDL`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `VNKY-MJTU`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `XPA8-9NBS`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `AL5E-VKRA`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `CEJC-5KUG`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---

## Identifiant de journal : `58CF-6FK4`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `NFPH-S6DR`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `VBUN-MT2Y`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---

## Identifiant de journal : `HXYV-G4SD`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `QPEN-FVNY`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `NGUD-HCK2`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `4XQT-2GSL`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `A3BX-5KL9`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `3EBK-ZEBW`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `KSAT-5FUN`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelles commandes fictives créent puis activent l’environnement virtuel ?
~~~~

---

## Identifiant de journal : `5VE4-56AR`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `BSZA-MELF`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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

</document>

Question : Quelle version de Python est requise ?
~~~~

---

## Identifiant de journal : `SVPL-E6S4`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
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
AVERTISSEMENT : Fixture documentation, entrée degraded : extraction incomplète par rapport à la référence ; bloc #depannage absent de l’entrée fournie à l’extracteur (unités : troubleshooting-heading, port-code).

</document>

Question : Quelle commande fictive permet de choisir le port 8080 ?
~~~~

---
