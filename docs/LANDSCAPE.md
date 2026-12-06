# État de l’art — servir le web aux agents

**Date de l’état de l’art : 3 décembre 2026.**

Ce document distingue les faits sourcés de l’analyse de positionnement. Les mentions **« plus de six mois »** signalent les sources publiées avant le 3 juin 2026. Les pages vivantes sans date de publication clairement identifiable sont également signalées.

La « maturité » décrit l’état des spécifications et des implémentations identifiées, **pas une part de marché**. Les chiffres de performance ou d’adoption présents dans certaines pages consultées ne sont pas repris : ils n’ont pas été mesurés par un script de ce dépôt.

## 1. MCP — Model Context Protocol

- **Objectif.** MCP standardise la connexion entre une application d’IA et des sources de contexte ou des capacités externes. Un serveur peut exposer des **ressources**, des **prompts** et des **outils**. ([Spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28))
- **Maturité.** La révision courante consultée est datée du **28 juillet 2026**, donc moins de six mois. Elle est accompagnée de SDK TypeScript, Python, Go et C#. C’est une base exploitable, mais pas figée : cette révision modifie profondément le protocole et introduit une politique d’obsolescence. ([Annonce officielle du 28 juillet 2026](https://blog.modelcontextprotocol.io/posts/2026-07-28/))
- **Sécurité.** L’autorisation HTTP est documentée, mais reste optionnelle selon le déploiement. Les descriptions et annotations d’outils doivent être considérées comme non fiables lorsqu’elles ne proviennent pas d’un serveur de confiance. ([Autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) ; [sécurité et consentement](https://modelcontextprotocol.io/specification/2026-07-28))
- **Ce que MCP ne couvre pas pour notre besoin.** MCP ne transforme pas automatiquement un site HTML en Markdown propre et ne définit pas un extracteur universel de contenu ou d’actions. Il fournit le contrat d’exposition, pas la qualité de l’extraction ni la sémantique propre à chaque site. **C’est une analyse de périmètre, pas un défaut de MCP.**

## 2. A2A — Agent2Agent

- **Objectif.** A2A permet à des agents indépendants de découvrir leurs capacités, déléguer des tâches et échanger des messages et artefacts sans partager leur mémoire, leurs outils ou leur état interne. ([Spécification A2A](https://a2a-protocol.org/latest/specification/))
- **Maturité.** Le projet dispose d’une spécification 1.x. GitHub Releases marque **v1.0.1 du 28 mai 2026** comme dernière version ; cette source a **plus de six mois**. Le dépôt reste actif, avec un commit visible du 30 novembre 2026. ([Releases A2A](https://github.com/a2aproject/A2A/releases) ; [dépôt A2A](https://github.com/a2aproject/A2A))
- **Point à revérifier.** La page de spécification mettait encore en avant la version 1.0.0 tandis que GitHub Releases affichait 1.0.1. Le numéro exact à implémenter devra donc être revérifié.
- **Ce qu’A2A ne couvre pas pour notre besoin.** A2A concerne la collaboration **entre agents**, pas la conversion d’une page web ni l’exposition directe des fonctions d’une page dans un navigateur.

## 3. WebMCP

- **Objectif.** WebMCP propose une API JavaScript permettant à une application web d’enregistrer des outils — nom, description, schémas et fonction d’exécution — pour des agents ou technologies d’assistance. ([Spécification WebMCP](https://webmachinelearning.github.io/webmcp/))
- **Maturité.** Le document consulté est un **Draft Community Group Report du 3 décembre 2026**. Il n’est **ni un standard W3C ni sur la voie de standardisation W3C**. Chrome documente un *origin trial*, accès expérimental limité dans le temps, dans Chrome 149 ; cet article du 9 juin 2026 a moins de six mois. ([Statut WebMCP](https://webmachinelearning.github.io/webmcp/) ; [annonce Chrome](https://developer.chrome.com/blog/ai-webmcp-origin-trial))
- **Ce que WebMCP ne couvre pas pour notre besoin.** WebMCP ne fournit ni version Markdown/JSON pour les agents sans navigateur, ni extracteur de contenu. Il concerne l’exécution d’outils dans une application web.

## 4. NLWeb

- **Objectif.** NLWeb combine un protocole d’interaction en langage naturel et une implémentation de référence. Son interface principale est `ask` ; les réponses utilisent des objets structurés, notamment avec Schema.org. Une instance peut également agir comme serveur MCP. ([Dépôt officiel NLWeb](https://github.com/nlweb-ai/NLWeb))
- **Maturité.** Le dépôt se présente comme une **implémentation de référence et une preuve de concept**. Le README n’est pas daté ; le dernier commit visible était du **10 juin 2026**, donc moins de six mois. La page `nlweb.ai/docs/specification` a renvoyé une erreur HTTP 500 lors de cette recherche : les détails ci-dessus reposent donc principalement sur le dépôt officiel.
- **Ce que NLWeb ne couvre pas pour notre besoin.** NLWeb vise une expérience conversationnelle complète. Son implémentation mobilise notamment des LLM et des magasins de recherche/vectoriels configurables. Pour un petit site voulant seulement publier une représentation propre et quelques actions déclaratives, cette pile peut dépasser le besoin.
- **Fraîcheur des données.** Le dépôt recommande de se connecter aux bases réelles plutôt que de dupliquer leur contenu lorsqu’il existe un risque d’obsolescence. ([README NLWeb](https://github.com/nlweb-ai/NLWeb))

## 5. llms.txt

- **Objectif.** `llms.txt` propose un fichier Markdown contenant un résumé et une sélection de liens utiles aux agents. La proposition recommande aussi des versions Markdown des pages et leur découverte par des liens `alternate` ou `describedby`. ([Proposition llms.txt](https://llmstxt.org/index.html))
- **Maturité.** La version **2.1 de novembre 2026** a moins de six mois. Il s’agit d’une **proposition communautaire**, pas d’une recommandation W3C ou d’un RFC. ([Historique des versions](https://llmstxt.org/changes.html))
- **Ce que llms.txt ne couvre pas.** C’est un index éditorial : il ne décrit pas un protocole d’exécution d’actions, ne remplace pas les règles d’accès et ne garantit pas qu’un agent donné le lira. ([Proposition et standards existants](https://llmstxt.org/index.html))

## 6. Négociation HTTP avec `Accept: text/markdown`

- **Objectif.** HTTP permet à un client d’indiquer les représentations acceptées avec `Accept`, tout en conservant une URL canonique. ([RFC 9110, section 12.5.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.5.1))
- **Type de média.** `text/markdown` est enregistré par le RFC 7763. Ce RFC **informationnel** ne définit pas un protocole d’agents. ([RFC 7763](https://www.rfc-editor.org/rfc/rfc7763.html))
- **Maturité et dates.** Le RFC 9110 date de **juin 2022** et le RFC 7763 de **mars 2016** : ces sources ont **plus de six mois**, mais restent des références stables. Le RFC 9110 a le statut d’Internet Standard.
- **Précautions.** Le client doit vérifier le `Content-Type` reçu. Lorsque la réponse varie selon `Accept`, `Vary: Accept` permet aux caches de distinguer les représentations. ([Négociation proactive](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.1) ; [`Vary`](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.5.5))
- **Ce que ce mécanisme ne couvre pas.** Il ne nettoie pas le HTML, ne découvre pas les actions, ne gère ni autorisation applicative ni confirmation utilisateur, et ne garantit pas que tous les agents envoient cet en-tête.

## 7. Schema.org

- **Objectif.** Schema.org est un vocabulaire communautaire de données structurées utilisable notamment avec JSON-LD, RDFa et Microdata. ([Présentation de Schema.org](https://schema.org/))
- **Maturité.** La version publiée **30.1 du 16 septembre 2026** a moins de six mois. ([Historique officiel](https://schema.org/docs/releases.html))
- **Actions.** `potentialAction`, `Action`, `EntryPoint`, `target` et les annotations d’entrée/sortie permettent de décrire une capacité d’action et sa cible. ([Documentation Actions](https://schema.org/docs/actions.html) ; [type `Action`](https://schema.org/Action))
- **Ce que Schema.org ne couvre pas.** Un balisage ne fournit pas, à lui seul, un protocole complet d’exécution avec authentification, cycle de vie, confirmation et sécurité. Sa présence ne garantit ni son exactitude ni sa fraîcheur. La page Actions consultée ne met pas clairement en avant sa propre date : elle est utilisée ici comme documentation du vocabulaire, en complément de la version 30.1 datée ci-dessus.

## 8. Outils existants de conversion HTML → Markdown/JSON pour agents

Cette section n’est pas un recensement exhaustif. Elle compare quatre approches représentatives : un service avec code auto-hébergeable, une plateforme open source complète, une bibliothèque Python et un service de CDN.

### 8.1 Jina Reader

- **Ce qu’il fait.** Reader convertit une URL en entrée exploitable par un LLM. Il peut récupérer des pages avec un navigateur headless ou un client léger, et produire notamment du Markdown, du texte, du HTML ou une capture. Le mode `frontmatter` ajoute des métadonnées YAML. Il traite également certains PDF et documents bureautiques. ([README officiel](https://github.com/jina-ai/reader))
- **Auto-hébergement.** Oui. Une image Docker de la branche open source est documentée. Cette branche fonctionne sans la couche de stockage MongoDB du SaaS ; il ne faut donc pas supposer une parité complète avec le service hébergé. ([Instructions d’auto-hébergement](https://github.com/jina-ai/reader#self-host-with-docker))
- **Licence.** Le code du dépôt est sous **Apache-2.0**. Cette affirmation concerne le dépôt ; elle ne doit pas être étendue automatiquement à tous les services hébergés, modèles ou ressources externes. ([Fichier LICENSE](https://github.com/jina-ai/reader/blob/main/LICENSE))
- **Ce qu’il ne couvre pas pour notre besoin.** Reader est un service de lecture et d’extraction, pas un standard de manifeste d’actions appartenant au site. Son frontmatter fournit déjà des métadonnées, mais pas le contrat de provenance commun à plusieurs moteurs que nous envisageons.
- **Date.** Le README n’a pas de date de publication globale ; sa dernière entrée de changelog visible est **avril 2026**, donc **plus de six mois**. Le dépôt était actif au 1er décembre 2026.

### 8.2 Firecrawl

- **Ce qu’il fait.** Firecrawl propose du scraping, du crawling, de la cartographie et de la recherche, avec sorties Markdown ou données structurées. Il propose aussi des fonctions d’interaction avec les pages et un serveur MCP. ([README officiel](https://github.com/firecrawl/firecrawl))
- **Auto-hébergement.** Oui, mais avec des différences selon les fonctions. Le socle ouvert couvre les principales API de scraping, crawling, cartographie et recherche. Certaines extractions LLM nécessitent un fournisseur supplémentaire ; Agent, Browser et Interact ne font pas partie du socle auto-hébergé par défaut. ([Comparaison officiel/Cloud](https://docs.firecrawl.dev/contributing/open-source-or-cloud) ; [guide d’auto-hébergement](https://docs.firecrawl.dev/contributing/self-host))
- **Licence.** Le dépôt principal est sous **GNU AGPL v3.0**. Ce choix de licence devra être pris en compte avant toute intégration ou modification exposée sur un réseau. ([Fichier LICENSE](https://github.com/firecrawl/firecrawl/blob/main/LICENSE))
- **Ce qu’il ne couvre pas pour notre besoin.** Les « actions » ou interactions de Firecrawl appartiennent à son API de scraping et d’automatisation. Elles ne constituent pas, à elles seules, un manifeste public, normalisé et prudent par lequel un site déclare ses actions aux agents.
- **Date.** Les pages de documentation consultées ne présentent pas de date de publication dans leur contenu extrait. Le dépôt était actif le 3 décembre 2026 ; les fonctions auto-hébergées devront être revérifiées sur la version retenue.

### 8.3 trafilatura

- **Ce qu’il fait.** Trafilatura est une bibliothèque et un outil en ligne de commande Python pour télécharger des pages, extraire le texte principal, les métadonnées et les commentaires, puis produire du TXT, Markdown, CSV, JSON, HTML, XML ou XML-TEI. ([Documentation officielle](https://trafilatura.readthedocs.io/en/latest/))
- **Auto-hébergement.** Oui : c’est une bibliothèque locale, sans service hébergé obligatoire ni base de données requise. Elle peut servir de moteur d’extraction dans notre propre serveur. ([Documentation et démarrage rapide](https://trafilatura.readthedocs.io/en/latest/))
- **Licence.** Les versions actuelles sont sous **Apache-2.0** ; les versions antérieures à la 1.8.0 étaient sous GPLv3+. ([Section licence](https://trafilatura.readthedocs.io/en/latest/#license))
- **Ce qu’il ne couvre pas pour notre besoin.** C’est une brique d’extraction, pas une passerelle complète : la négociation HTTP, les adaptateurs MCP/WebMCP, le manifeste d’actions et la politique de confirmation restent à construire autour.
- **Date.** Documentation de la version 2.4.0 consultée le 3 décembre 2026 ; aucune date de publication propre à la page n’est utilisée ici.

### 8.4 Cloudflare Markdown for Agents

- **Ce qu’il fait.** Pour une zone Cloudflare compatible où la fonction est activée, le CDN récupère le HTML d’origine et le convertit à la volée lorsque le client envoie `Accept: text/markdown`. La réponse utilise `text/markdown`, inclut `Vary: Accept`, peut contenir des métadonnées YAML et conserve les blocs JSON-LD dans un bloc de code. ([Documentation Cloudflare](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/))
- **Observabilité côté propriétaire.** Le tableau de bord, les logs, l’API GraphQL et les traces permettent au propriétaire du site de distinguer des conversions complètes, partielles, en erreur ou sans issue terminale connue. Ils exposent aussi des indicateurs de limites de contenu : entrée tronquée, frontmatter omis ou JSON-LD omis. **Ces statuts et indicateurs sont documentés dans les outils d’observabilité du propriétaire ; ils ne sont pas présentés comme des métadonnées ajoutées à la réponse HTTP servie à l’agent.** ([Analytics et interprétation](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/#analytics) ; [Cloudflare Traces](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/#cloudflare-traces))
- **`Content-Signal`.** La réponse peut porter l’en-tête `Content-Signal`, qui exprime des préférences relatives à l’usage du contenu, notamment pour l’entraînement, la recherche ou l’entrée d’un système d’IA. Cloudflare préserve la valeur fournie par l’origine ou applique sa valeur par défaut documentée. **Ce signal concerne l’usage du contenu, pas le statut ou la fidélité de la conversion.** ([Politique Content Signals](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/#content-signals-policy))
- **Auto-hébergement.** **Non.** La documentation décrit un service activable sur une zone Cloudflare, pas un composant installable sur un serveur ordinaire ou chez un autre hébergeur.
- **Licence.** Il s’agit d’un **service managé Cloudflare**, soumis à ses conditions ; la documentation ne fournit pas de licence de code auto-hébergeable. Elle précise que la fonction est disponible sur certaines offres. ([Documentation et disponibilité](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/))
- **Ce qu’il ne couvre pas pour notre besoin.** Le service documenté convertit du HTML en Markdown ; il ne produit pas un manifeste JSON d’actions et n’exécute pas ces actions. Les statuts de conversion et indicateurs de troncature restent des informations d’observabilité côté propriétaire, pas une trace de conversion lisible par l’agent dans la réponse.
- **Date.** Page mise à jour le **25 novembre 2026**, donc moins de six mois, et consultée le 3 décembre 2026.

# Ce qui manque

## Ce que cette recherche invalide

L’hypothèse initiale doit être révisée honnêtement :

- **« Il manque un convertisseur HTML → Markdown/JSON auto-hébergeable » : cette hypothèse ne tient plus.** trafilatura, Jina Reader et Firecrawl couvrent déjà une grande partie de ce besoin, avec des compromis différents.
- **« Il manque un moyen de servir du Markdown par négociation HTTP » : cette hypothèse ne tient plus non plus.** Cloudflare le propose comme service managé, et le mécanisme HTTP peut être implémenté directement.
- **« Les métadonnées sont absentes des convertisseurs » : ce serait inexact.** Jina Reader propose un frontmatter, Cloudflare extrait des métadonnées et conserve JSON-LD, et Firecrawl renvoie des métadonnées de scraping.

La conversion seule ne peut donc pas être l’argument principal d’agent-web-kit.

## L’hypothèse plus étroite qui reste

Il reste une **hypothèse de différenciation à tester**, sans prétendre qu’aucun outil ne la couvre déjà :

1. **Une provenance vérifiable et portable entre moteurs.** Le kit définirait un contrat stable indiquant notamment l’URL source, l’URL canonique, la date de récupération, l’empreinte du contenu, l’extracteur et sa version, la configuration utilisée et les avertissements. L’objectif n’est pas simplement d’avoir des métadonnées, mais de pouvoir expliquer et reproduire une extraction quel que soit le moteur.
2. **Une trace d’extraction portée dans la réponse et lisible par l’agent.** Des journaux, indicateurs et tableaux de bord existent déjà côté serveur ou propriétaire, comme le montre Cloudflare. Le manque éventuel n’est donc **pas l’absence de toute trace côté serveur**, mais l’absence d’un contrat portable qui expose à l’agent, dans la réponse elle-même, les avertissements, troncatures et limites de l’extraction. Le kit devrait porter ces informations dans le Markdown ou le JSON et distinguer « information absente de la source » et « information omise ou perdue pendant la conversion ».
3. **Une description prudente des actions.** Le kit séparerait clairement découverte et exécution, resterait en lecture seule par défaut et décrirait explicitement les effets de bord, l’authentification et la confirmation nécessaires. Il réutiliserait Schema.org et WebMCP lorsque possible au lieu d’inventer systématiquement un vocabulaire.
4. **Un assemblage petit et remplaçable.** Le projet pourrait utiliser trafilatura ou un service externe comme moteur, plutôt que réécrire un extracteur, et concentrer son code sur le contrat de sortie, les adaptateurs et les tests.

**Cette hypothèse tient donc sous une forme réduite et conditionnelle.** Elle devra être confrontée à un prototype comparatif. Si Jina Reader, Firecrawl, trafilatura et quelques adaptateurs existants suffisent déjà, agent-web-kit devra rester un petit connecteur, contribuer aux projets amont, ou renoncer à devenir un projet autonome.

# Positionnement d’agent-web-kit

**agent-web-kit serait une couche d’adaptation auto-hébergeable et auditable, pas un énième convertisseur ni un nouveau protocole d’agents.**

- **Extraction :** utiliser un moteur existant et interchangeable ; trafilatura est un candidat naturel à évaluer pour le Python, tandis que Jina Reader et Firecrawl peuvent être des backends optionnels. Aucun choix de dépendance n’est arrêté.
- **Représentation :** produire du Markdown et du JSON avec une URL canonique, des **métadonnées de provenance** et des avertissements d’extraction normalisés, lisibles par l’agent dans la réponse.
- **Découverte :** prendre en charge HTTP `Accept`, les liens vers des variantes, `llms.txt` et Schema.org sans exiger qu’ils soient tous présents.
- **Actions :** publier un manifeste conservateur, distinguer strictement lire et agir, et ne jamais exécuter une action à effet par défaut.
- **Interopérabilité :** exposer ces capacités par MCP, puis envisager WebMCP ou NLWeb comme adaptateurs. A2A reste hors du premier périmètre.
- **Preuve :** comparer les moteurs sur des fixtures identiques et ne publier des mesures que si un script du dépôt permet de les reproduire.

Le premier incrément devrait donc être : **un backend d’extraction réutilisé, un contrat de sortie traçable et lisible par l’agent, une description d’actions sans effet de bord par défaut, et des tests d’interopérabilité**.
