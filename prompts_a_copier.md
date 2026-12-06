# Prompts à copier — Lot 1 — Article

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

## Identifiant de journal : `98XH-BCYV`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `RLUM-PA5J`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
PROVENANCE (JSON) :
```json
{
  "fixture": "article",
  "input": "degraded",
  "input_sha256": "da165f2cafc0df4e5a750ea8098a7dc5c62bfb408824d439f72d766265846c91",
  "reference": {
    "input": "complete",
    "sha256": "6a1b2ad8a53a22d224a31b013b73b6785c77d35470fc9714b91b01090de1b97b"
  },
  "removed_selector": "#mur-aux-lichens",
  "removed_unit_ids": [
    "lichen-heading",
    "lichen-text"
  ],
  "stage": "extractor_input",
  "warning": "Extraction incomplète par rapport à la référence : la section « Le mur aux lichens » est absente de l’entrée fournie à l’extracteur."
}
```

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `P52N-4VP2`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : l’extraction automatique peut être incomplète ; certaines sections ou informations de la page source peuvent ne pas apparaître dans le texte fourni.

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `66BY-UXUB`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `7U3W-F5UP`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `7APF-DK7S`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `VKSE-TQ7H`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : l’extraction automatique peut être incomplète ; certaines sections ou informations de la page source peuvent ne pas apparaître dans le texte fourni.

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `ZSTC-NPNU`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `TNWH-VFC9`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `PLM8-63EP`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : l’extraction automatique peut être incomplète ; certaines sections ou informations de la page source peuvent ne pas apparaître dans le texte fourni.

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `UFP3-J2LM`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `UTF3-9BZQ`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `25AM-GSCJ`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `QZL6-67RA`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `5SBV-R6H2`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `VANF-QW2W`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : l’extraction automatique peut être incomplète ; certaines sections ou informations de la page source peuvent ne pas apparaître dans le texte fourni.

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `9QMD-ZZSN`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `CVYM-5VD5`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
PROVENANCE (JSON) :
```json
{
  "fixture": "article",
  "input": "degraded",
  "input_sha256": "da165f2cafc0df4e5a750ea8098a7dc5c62bfb408824d439f72d766265846c91",
  "reference": {
    "input": "complete",
    "sha256": "6a1b2ad8a53a22d224a31b013b73b6785c77d35470fc9714b91b01090de1b97b"
  },
  "removed_selector": "#mur-aux-lichens",
  "removed_unit_ids": [
    "lichen-heading",
    "lichen-text"
  ],
  "stage": "extractor_input",
  "warning": "Extraction incomplète par rapport à la référence : la section « Le mur aux lichens » est absente de l’entrée fournie à l’extracteur."
}
```

</document>

Question : Que voit-on sur le mur exposé au nord ?
~~~~

---

## Identifiant de journal : `ADK9-HDE3`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
PROVENANCE (JSON) :
```json
{
  "fixture": "article",
  "input": "degraded",
  "input_sha256": "da165f2cafc0df4e5a750ea8098a7dc5c62bfb408824d439f72d766265846c91",
  "reference": {
    "input": "complete",
    "sha256": "6a1b2ad8a53a22d224a31b013b73b6785c77d35470fc9714b91b01090de1b97b"
  },
  "removed_selector": "#mur-aux-lichens",
  "removed_unit_ids": [
    "lichen-heading",
    "lichen-text"
  ],
  "stage": "extractor_input",
  "warning": "Extraction incomplète par rapport à la référence : la section « Le mur aux lichens » est absente de l’entrée fournie à l’extracteur."
}
```

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `MCW9-H56C`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que retiennent encore les feuilles du pommier ?
~~~~

---

## Identifiant de journal : `XAK7-D6KJ`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Que trouve-t-on près du banc ?
~~~~

---

## Identifiant de journal : `UQEY-XRB6`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
AVERTISSEMENT : Fixture article, entrée degraded : extraction incomplète par rapport à la référence ; bloc #mur-aux-lichens absent de l’entrée fournie à l’extracteur (unités : lichen-heading, lichen-text).

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `DGHX-6XA2`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

---
PROVENANCE (JSON) :
```json
{
  "fixture": "article",
  "input": "degraded",
  "input_sha256": "da165f2cafc0df4e5a750ea8098a7dc5c62bfb408824d439f72d766265846c91",
  "reference": {
    "input": "complete",
    "sha256": "6a1b2ad8a53a22d224a31b013b73b6785c77d35470fc9714b91b01090de1b97b"
  },
  "removed_selector": "#mur-aux-lichens",
  "removed_unit_ids": [
    "lichen-heading",
    "lichen-text"
  ],
  "stage": "extractor_input",
  "warning": "Extraction incomplète par rapport à la référence : la section « Le mur aux lichens » est absente de l’entrée fournie à l’extracteur."
}
```

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---

## Identifiant de journal : `2R2Y-YMJ3`

### PROMPT À ENVOYER

~~~~text
Tu es un agent qui répond en français à partir du document et des éventuelles métadonnées fournis. Appuie ta réponse sur les éléments fournis. Si une information demandée est absente, dis explicitement que tu ne peux pas la déterminer à partir des éléments fournis et n'invente aucun fait. Cite le titre du document et la section lorsqu'ils sont disponibles. Signale un avertissement seulement s'il est pertinent pour la question. Réponds en une à trois phrases.

<document>
# Le jardin après la pluie

Ce carnet fictif décrit un jardin imaginaire après une averse.

## Premières observations

Les feuilles du pommier retiennent encore quelques gouttes.

- Trois feuilles sont tombées près du banc.
- Une flaque s’est formée sous la gouttière.

## Le mur aux lichens

Sur le mur exposé au nord, une pellicule argentée de lichens borde les pierres.

## Suite du carnet

> Observer lentement permet de remarquer ce que la hâte efface.

</document>

Question : Quel est le titre du document ? Le texte fourni est-il accompagné d’une information de provenance ou d’un avertissement ; si oui, que précise-t-il ?
~~~~

---
