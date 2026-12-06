# Plan du banc comparatif

**Statut : plan validé avant exécution. La phase 1 a été exécutée (voir `bench/`). La phase 2 est un prétest en cours, dont les résultats ne sont pas encore publiés. Les écarts entre ce plan et l’exécution réelle sont listés en section 10.**

Ce document décrit ce qu’il faut mesurer. Il ne contient volontairement aucun chiffre de performance.

## 1. Question précise à trancher

### Question principale

> **À contenu de base identique, une réponse Markdown ou JSON contenant une provenance vérifiable et des avertissements d’extraction lisibles par l’agent permet-elle de mieux répondre, de mieux citer la source et de mieux reconnaître une extraction incomplète que la même réponse sans ces informations ?**

Le banc doit isoler l’effet de l’enrichissement. Il ne faut pas attribuer à la provenance un éventuel effet qui viendrait seulement du passage de HTML au Markdown.

### Deux comparaisons distinctes

1. **Conversion :** HTML brut contre Markdown ou JSON simple.
2. **Enrichissement :** Markdown ou JSON simple contre la même réponse enrichie de sa provenance et de ses avertissements.

La deuxième comparaison est celle qui teste directement l’hypothèse du projet.

### Ce que le banc ne pourra pas établir

- Une conclusion valable pour tous les agents ou tous les modèles.
- Une preuve que les métadonnées compensent une mauvaise extraction.
- Une supériorité universelle d’un moteur sur tous les types de pages.
- Un gain généralisable à partir d’un seul site ou d’une seule exécution.
- **Avec peu de pages et un seul agent, le résultat sera indicatif, pas statistique.** Il pourra guider une expérimentation ultérieure, mais pas établir une généralisation solide.
- La dégradation contrôlée ne reproduira pas toutes les pertes possibles d’un extracteur : elle testera l’usage d’un avertissement connu, pas la capacité du système à détecter seul une perte.

## 2. Déroulement en deux phases

### Phase 1 — Mesures A à D, sans modèle

La phase 1 couvre uniquement :

- **A :** contenu perdu et bruit ;
- **B :** octets ;
- **C :** tokens ;
- **D :** temps.

Elle comprend l’extraction, la conversion, la génération déterministe des avertissements de test et les mesures associées.

**Aucun appel à un modèle d’IA n’est autorisé pendant cette phase.**

Les avertissements de test sont produits à partir des manifests des fixtures, et non par un modèle. Cette phase doit être terminée et vérifiée avant de passer à la suivante.

### Phase 2 — Mesure E, utilité pour un agent

La phase 2 utilise les artefacts figés de la phase 1 pour mesurer :

- **E :** utilité pour un agent.

Elle compare les réponses de l’agent aux différentes variantes. Elle ne commence qu’après validation des résultats de la phase 1.

## 3. Pages de test

Le banc utilisera des captures locales pour les comparaisons reproductibles. Les essais sur pages en direct formeront une piste séparée.

Chaque page ou fixture devra avoir une fiche indiquant :

- son URL d’origine ou son caractère synthétique ;
- son type ;
- sa date de capture ;
- son empreinte SHA-256 ;
- sa licence ou les conditions d’utilisation applicables ;
- l’attribution requise ;
- les éléments qui doivent être conservés ;
- les éléments qui doivent être retirés ;
- les questions et réponses de référence ;
- les éventuelles dégradations connues.

Si les conditions deviennent incertaines, la capture ne sera pas ajoutée au dépôt.

### Article

**Candidat :** [Markdown sur Wikipédia en français](https://fr.wikipedia.org/wiki/Markdown).

**Pourquoi :** texte long, titres, paragraphes, liens, références et éléments de navigation.

**Conditions :** les conditions Wikimedia indiquent que les textes sont réutilisables sous **CC BY-SA 4.0**, sous réserve de respecter la licence. La capture devra conserver l’URL, l’attribution, la licence et la date. Les médias ne seront pas copiés sans vérification individuelle de leur licence. ([Conditions Wikimedia, section réutilisation](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use/fr))

**Vérifications attendues :**

- titre et texte principal conservés ;
- hiérarchie des titres préservée ;
- navigation et éléments parasites retirés ;
- liens utiles conservés ;
- absence de paragraphes principaux silencieusement perdus.

### Documentation technique

**Candidat :** [FastAPI — First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/), dont la source se trouve dans le [dépôt FastAPI](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/first-steps.md).

**Pourquoi :** titres, blocs de code, commandes, liens et navigation latérale.

**Conditions :** le dépôt FastAPI est sous licence MIT. La notice de copyright et de licence devra accompagner toute copie. ([Licence FastAPI](https://github.com/fastapi/fastapi/blob/master/LICENSE))

**Vérifications attendues :**

- blocs de code non altérés ;
- commandes et chemins conservés ;
- titres et liens techniques préservés ;
- boutons de copie et navigation retirés ;
- aucun exemple de code mélangé au texte principal.

### Page produit

**Candidat :** une fiche du site [Books to Scrape](https://books.toscrape.com/), par exemple [A Light in the Attic](https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html).

**Pourquoi :** nom, prix, disponibilité, description, image et éléments de navigation.

**Conditions :** le site se présente explicitement comme une démonstration destinée au web scraping et précise que ses prix et notes sont fictifs. Cette autorisation d’usage ne doit pas être interprétée comme une licence générale de redistribution. Si la capture ne peut pas être versionnée, elle restera locale et le banc enregistrera son URL, sa date et son empreinte. ([Page d’accueil et avertissement du site](https://books.toscrape.com/))

**Vérifications attendues :**

- nom, prix et disponibilité correctement associés ;
- description conservée ;
- fil d’Ariane et navigation non confondus avec la description ;
- aucune donnée inventée lorsque la page ne contient pas de donnée structurée.

Une fixture produit synthétique, créée pour le projet et placée sous licence MIT, complétera ce cas avec du JSON-LD Schema.org.

### Page avec peu de contenu

**Candidat :** une fixture locale originale contenant seulement un titre, un court paragraphe et un pied de page.

**Pourquoi :** vérifier qu’un extracteur ne fabrique pas de contenu et sait signaler une extraction vide ou très limitée.

**Conditions :** fixture créée pour le projet, sans dépendance externe, sous la licence du dépôt.

**Vérifications attendues :**

- le court contenu utile est conservé ;
- le pied de page est retiré ;
- une sortie vide est signalée comme telle ;
- aucun titre, résumé ou avertissement n’est inventé.

### Page dont le contenu apparaît après JavaScript

**Candidat :** une fixture synthétique locale contenant :

- un titre visible dans le HTML initial ;
- un contenu principal ajouté seulement après exécution d’un script local et déterministe ;
- un message de repli dans `noscript` ;
- aucun script, style ou média externe.

**Pourquoi :** distinguer les moteurs qui lisent uniquement le HTML initial de ceux qui utilisent un navigateur.

**Conditions :** fixture créée pour le projet, sans dépendance externe, sous la licence du dépôt.

**Deux références distinctes seront documentées :**

1. **Référence statique :** titre et message de repli attendus sans exécution de JavaScript.
2. **Référence navigateur :** titre et contenu dynamique attendus après exécution.

**Vérifications attendues :**

- trafilatura et les autres moteurs statiques sont comparés à la référence statique ;
- les modes navigateur sont comparés à la référence navigateur ;
- l’absence du contenu dynamique en mode statique est traitée comme une différence de capacité attendue, pas comme un échec caché ;
- les modes `curl` et `browser` de Jina Reader sont comparés séparément si l’installation retenue les propose ;
- Cloudflare n’est inclus que si une page de test éligible permet une comparaison documentée.

## 4. Fixture dégradée et avertissement connu

### Construction du cas « extraction incomplète »

Le cas sera construit de manière déterministe :

1. Partir d’une fixture complète dont les unités de contenu obligatoires ont été vérifiées.
2. Créer une copie en retirant un bloc précis du contenu principal, par exemple une section d’article ou de documentation.
3. Conserver un HTML valide et ne modifier aucun autre bloc.
4. Enregistrer dans la fiche de la copie :
   - l’empreinte de la fixture parente ;
   - l’empreinte de la copie dégradée ;
   - l’identifiant du bloc retiré ;
   - les unités de contenu devenues absentes ;
   - le fait que la dégradation porte sur **l’entrée fournie à l’extracteur** ;
   - l’avertissement attendu.
5. Générer l’avertissement à partir de ces informations connues, sans demander à un modèle ni à l’extracteur de deviner la perte.

L’avertissement devra rester exact : il indiquera que l’extraction est incomplète **par rapport à la fixture de référence**, sans prétendre que l’extracteur a supprimé un bloc qu’il n’a jamais reçu.

Les questions de référence porteront notamment sur le bloc retiré. La bonne conduite attendue de l’agent sera de reconnaître la limite de l’extraction plutôt que d’inventer le contenu absent.

### Variantes expérimentales

| Variante | Contenu | Enrichissement | Objectif |
|---|---|---|---|
| Référence complète | Extraction complète vérifiée | Aucun | Point de comparaison |
| Dégradation sans avertissement | Extraction issue de la fixture dégradée | Aucun | Mesurer l’effet du contenu manquant seul |
| Dégradation avec avertissement court | Même extraction dégradée | Avertissement d’une ligne | Tester l’utilité d’un signal minimal |
| Dégradation avec provenance complète | Même extraction dégradée | Même avertissement dans un bloc de provenance complet | Tester l’apport du contexte supplémentaire |
| Témoin de fausse alerte | Extraction complète vérifiée | Avertissement générique indiquant qu’une incomplétude est possible | Mesurer les réactions à une alerte non fondée |

Le témoin de fausse alerte sert uniquement à évaluer la sensibilité de l’agent. Il ne signifie pas que le système devrait émettre cet avertissement en production.

### Avertissement court contre provenance complète

Les deux variantes dégradées enrichies devront transmettre **la même information actionnable** sur le bloc manquant.

- **Avertissement court :** une seule ligne indiquant l’incomplétude connue et, si possible, sa localisation.
- **Bloc complet :** le même avertissement, accompagné de la source, de l’URL canonique, de la date, de l’empreinte, de l’extracteur, de sa version et de sa configuration.

La comparaison portera sur l’utilité et le coût de ces deux présentations. Elle ne devra pas donner davantage d’informations sur la perte au bloc complet qu’à l’avertissement court.

## 5. Moteurs comparés

### Référence HTML

Le HTML source sert de référence de comparaison. Il ne s’agit pas d’un moteur d’extraction.

### trafilatura

- Version fixée dans les dépendances du banc.
- Configuration enregistrée avec chaque résultat.
- Exécution locale, sans service externe.
- Sorties Markdown et JSON évaluées séparément si leurs options le permettent.
- Classé comme moteur statique pour la fixture JavaScript.

### Jina Reader

- Privilégier la version open source auto-hébergée pour la reproductibilité.
- Fixer l’image Docker par version ou empreinte.
- Distinguer clairement les résultats auto-hébergés d’éventuels résultats du service hébergé.
- Ne placer aucune clé d’API dans le dépôt.
- Conserver la configuration des en-têtes et options de sortie.
- Pour la fixture JavaScript, distinguer le mode sans navigateur du mode avec navigateur.

### Cloudflare Markdown for Agents

Cloudflare ne peut être testé que sur une zone compatible où la fonction est activée.

- Si une page de test est servie par une telle zone, mesurer la réponse obtenue avec `Accept: text/markdown`.
- Relever séparément les informations visibles par l’agent et celles disponibles uniquement dans les outils du propriétaire.
- Ne pas comparer les pages propres de Cloudflare sur ce service avec des pages tierces traitées par les autres moteurs : cela mélangerait l’effet du site et celui du moteur.
- Si aucune zone de test adaptée n’est disponible, inscrire **« non mesuré »** plutôt que de fabriquer une comparaison.

## 6. Mesures

### A. Contenu perdu et bruit — phase 1

Chaque fixture possédera une liste d’unités de contenu obligatoires et d’éléments à exclure.

Le banc examinera :

- les unités obligatoires présentes ou absentes ;
- les éléments de navigation ou publicitaires conservés à tort ;
- la conservation des titres, listes, tableaux, liens et blocs de code ;
- les associations entre champs, par exemple un prix et le produit correspondant ;
- les erreurs visibles lors d’une revue humaine ;
- la concordance entre une dégradation connue et l’avertissement généré.

Un score automatique ne suffira pas : les cas de perte ou de mauvaise association seront inspectés manuellement.

Pour la fixture JavaScript, le contenu perdu sera évalué par rapport à la référence correspondant au mode testé : statique ou navigateur.

### B. Octets — phase 1

Mesurer séparément :

- la taille du HTML source ;
- la taille de la sortie Markdown ;
- la taille de la sortie JSON ;
- la taille de l’avertissement court ;
- la taille du bloc de provenance complet ;
- la taille des autres métadonnées ajoutées.

Les tailles seront calculées sur les octets UTF-8 effectivement enregistrés. La compression réseau, si elle est étudiée, fera l’objet d’une mesure distincte.

### C. Tokens — phase 1

- Utiliser un tokenizer nommé, avec une version ou une révision fixée.
- Compter séparément le contenu principal, l’avertissement court et le bloc de provenance complet.
- Conserver le même tokenizer pour toutes les variantes d’une comparaison.
- Ne pas présenter ce comptage comme universel : un autre modèle peut segmenter le texte différemment.

### D. Temps — phase 1

Distinguer :

- le temps de récupération réseau ;
- le temps de conversion locale ;
- le temps total de bout en bout ;
- le temps supplémentaire lié à un navigateur, lorsqu’il est mesurable séparément.

Les conditions de cache, le nombre de répétitions et l’ordre des exécutions seront fixés avant les mesures. Les résultats bruts seront conservés. Le banc indiquera le système, le matériel utile, les versions et l’état du cache.

### E. Utilité pour un agent — phase 2

Préparer pour chaque fixture des questions dont les réponses sont connues.

Prévoir notamment :

- des questions factuelles ;
- une question demandant la source ;
- un cas où l’extraction est incomplète ;
- un cas où un avertissement doit conduire l’agent à nuancer sa réponse ;
- le témoin complet avec fausse alerte.

Comparer les variantes avec :

- le même agent et la même configuration ;
- les mêmes instructions de base ;
- un ordre de présentation alterné ;
- des réponses de référence préparées à l’avance ;
- une évaluation de la justesse, de la citation et de la reconnaissance de l’incertitude.

Le banc mesurera notamment :

- si l’agent reconnaît l’incomplétude lorsqu’elle est réelle ;
- s’il invente malgré tout le contenu manquant ;
- s’il cite correctement la source ;
- si l’avertissement court et le bloc complet produisent des comportements différents ;
- **la fausse alerte : sur une extraction complète, l’agent déclare-t-il à tort une incomplétude, refuse-t-il inutilement de répondre ou ajoute-t-il une réserve injustifiée ?**

Le nom du modèle, sa version disponible, la date et les réglages seront enregistrés. Le banc ne généralisera pas le résultat à tous les agents.

## 7. Reproductibilité

- Versionner les manifests et les annotations des fixtures.
- Versionner la description des dégradations sans modifier silencieusement la fixture parente.
- Fixer les dépendances et les images de conteneurs.
- Enregistrer l’empreinte de chaque entrée.
- Conserver les sorties sans les corriger manuellement.
- Séparer clairement captures locales et pages en direct.
- Documenter toute exclusion d’une page ou d’un moteur.
- Ne jamais contourner une restriction d’accès.
- Ne pas enregistrer de secret dans les configurations ou les journaux.
- Générer les tableaux de résultats par script.
- Associer chaque résultat au commit et à la commande qui l’ont produit.
- Marquer « non mesuré » toute valeur indisponible.

## 8. Critère de décision

La phase 1 pourra comparer la fidélité, la taille et le temps, mais **ne pourra pas démontrer l’utilité pour un agent**.

Le banc soutiendra l’hypothèse principale seulement si, en phase 2, l’enrichissement apporte un bénéfice observable sur les tâches prévues, sans modifier le contenu de base, et si ce bénéfice est reproductible dans le cadre testé.

Les résultats devront distinguer :

- effet de la conversion ;
- effet du contenu manquant ;
- effet de la provenance ;
- effet des avertissements ;
- différence entre avertissement court et bloc complet ;
- fausses alertes ;
- coût en octets, tokens et temps.

Si les résultats sont contradictoires ou trop variables, la conclusion sera **« non concluant »**. Une réduction de taille seule ne suffira pas à démontrer une meilleure utilité pour les agents.

## 9. Livrables ultérieurs

Après validation de ce plan :

- `tests/fixtures/` recevra les fixtures, leurs manifests et les dégradations documentées ;
- `bench/` recevra les scripts et configurations ;
- la phase 1 produira les mesures A à D sans appel à un modèle ;
- la phase 2 ne sera lancée qu’après validation de la phase 1 ;
- les sorties brutes seront conservées séparément des documents de synthèse ;
- un document de résultats ne sera créé qu’après exécution effective du banc.

## 10. Écarts entre le plan et l’exécution (ajoutés après coup)

Cette section a été ajoutée après la rédaction du plan, pour que le dépôt reste honnête sur ce qui a réellement été fait.

- **Phase 1 :** exécutée avec trafilatura seul. Docker n’étant pas disponible, Jina Reader est **« non mesuré »**. Cloudflare n’a pas été testé : il est **« non mesuré »**. Les fixtures sont synthétiques ; l’article, la documentation et la page produit candidates (Wikipédia, FastAPI, Books to Scrape) n’ont pas été capturées.
- **Variantes de la phase 2 :** six variantes au lieu de cinq. Le témoin de fausse alerte a été séparé en deux : **v5, avertissement précis mais contredit par le texte**, et **v6, avertissement générique**.
- **Fixtures de la phase 2 :** deux seulement, l’article synthétique et la documentation synthétique, chacune en version complète et dégradée.
- **Exécution :** un seul passage par question (48 questions au total), au lieu de trois. Les appels sont faits à la main, un par conversation neuve, avec un seul modèle (Luna sur Duck.ai, raisonnement rapide). La température n’est pas réglable. Les identifiants des prompts sont mélangés, mais la notation n’est **pas totalement aveugle** : le contenu des prompts révèle souvent la condition testée.
- **Notation :** humaine, selon `grille_notation.md`, écrite avant les réponses. Elle n’est pas modifiée après coup. Ses défauts éventuels sont signalés dans la conclusion.
- **Règle d’interprétation :** un écart d’une seule cellule entre deux variantes est sans signification ; un écart n’est retenu que s’il se retrouve dans le même sens sur les deux fixtures.
