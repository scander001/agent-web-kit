# agent-web-kit

## Question à tester

> **Une réponse Markdown ou JSON, enrichie de sa provenance et de ses avertissements d’extraction, est-elle utile aux agents ?**

Le projet part de cette question, pas d’une affirmation. Il cherche notamment à vérifier si ces informations aident un agent à citer sa source, à repérer une extraction incomplète et à exprimer une incertitude appropriée.

## État du projet

**agent-web-kit est en phase de recherche.** Aucun serveur, protocole ou bénéfice n’est présenté comme acquis.

- **Recherche :** [docs/LANDSCAPE.md](docs/LANDSCAPE.md) compare les standards et outils existants.
- **Plan d’évaluation :** [docs/BENCH_PLAN.md](docs/BENCH_PLAN.md) décrit ce qui sera mesuré et comment.
- **Phase 1 (terminée) :** mesures locales avec trafilatura sur cinq fixtures synthétiques. Ce sont des vérifications de fonctionnement, pas des mesures de performance généralisables. Voir `bench/`.
- **Phase 2 (en cours) :** prétest indicatif sur l’utilité des avertissements pour un agent, avec un seul modèle (Luna, sur Duck.ai, raisonnement rapide, un passage par question, notation humaine). Le protocole, les prompts et la grille de notation sont publiés avant les résultats. Les résultats ne sont pas encore publiés.

Aucun chiffre de performance ne sera publié sans un script du dépôt permettant de reproduire la mesure. Les résultats préciseront leur méthode, leur environnement et leurs limites.

## Le paysage en dix lignes

1. **MCP** expose des ressources, prompts et outils aux applications d’IA, sans fournir l’extraction propre d’un site HTML.
2. **A2A** organise la collaboration entre agents, pas la conversion des pages web.
3. **WebMCP** permet à une page d’exposer des outils JavaScript dans un navigateur, mais reste expérimental.
4. **NLWeb** vise une interface conversationnelle complète au-dessus des contenus structurés d’un site.
5. **llms.txt** propose un index Markdown éditorial, sans garantir sa lecture par les agents ni décrire l’exécution d’actions.
6. **La négociation HTTP** permet de demander `text/markdown`, mais ne réalise ni le nettoyage ni la description des actions.
7. **Schema.org** décrit les entités et certaines actions, sans fournir à lui seul un protocole sûr d’exécution.
8. **trafilatura, Jina Reader et Firecrawl** montrent que la conversion et l’auto-hébergement ne suffisent plus à différencier le projet.
9. **Cloudflare Markdown for Agents** convertit à la périphérie de son réseau ; ses statuts de conversion et indicateurs de troncature sont documentés côté propriétaire, pas comme une trace lisible par l’agent dans la réponse.
10. **L’hypothèse restante** est donc un contrat portable de provenance et d’avertissements, accompagné d’une description prudente des actions.

L’analyse détaillée et ses sources sont dans [docs/LANDSCAPE.md](docs/LANDSCAPE.md).

## Ce que le projet ne promet pas

- Aucun gain de tokens, de temps, de coût ou de qualité n’est affirmé sans mesure reproductible.
- Le projet ne prétend pas qu’un format sera accepté par tous les agents.
- Il ne remplace ni MCP, ni WebMCP, ni NLWeb, ni A2A, ni les standards du web.
- Il ne doit pas exécuter d’action ayant un effet par défaut.

## Organisation actuelle du dépôt

- `docs/` : recherche et plan d’évaluation ;
- `bench/` : scripts et résultats de la phase 1 ;
- `tests/` : tests et fixtures de la phase 1 ;
- à la racine, pour la phase 2 : `prompts_a_copier.md` (lot article), `prompts_documentation.md`, `grille_notation.md`, `questions_et_references.json`, `control_prompts.py` et `variantes/`. Ils pourront être rangés dans `bench/phase2/` plus tard.

Le dossier `server/` n’existe pas encore : aucun serveur n’est implémenté.

## Stack envisagée

- Python 3.11 ou ultérieur ;
- FastAPI lorsque le serveur deviendra nécessaire ;
- pytest pour les tests ;
- des fixtures locales et des benchmarks reproductibles.

Ces choix décrivent une direction de travail, pas une implémentation déjà disponible.

## Licence

Le code du projet est proposé sous [licence MIT](LICENSE). Les éventuelles fixtures tierces conservent leur licence et leur attribution, documentées séparément.
