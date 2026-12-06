# Conventions du projet

## Mission

Construire et évaluer agent-web-kit sans confondre hypothèse, implémentation et résultat mesuré.

La question directrice est :

> Une réponse enrichie de sa provenance et de ses avertissements d’extraction est-elle utile aux agents ?

## Règles de travail

- Avancer **une étape à la fois**, puis s’arrêter pour validation.
- Montrer les fichiers avant leur ajout au dépôt.
- Ne rien envoyer sur GitHub sans accord explicite.
- Ne jamais demander ni enregistrer de mot de passe, jeton ou clé secrète.
- Préférer un petit changement vérifiable à une grande refonte.
- Ne pas présenter une fonctionnalité comme terminée tant qu’elle n’a pas été testée.

## Honnêteté documentaire

- **Aucune statistique non mesurée dans les documents.**
- Ne jamais inventer un chiffre de performance, d’adoption, de coût ou de qualité.
- Toute mesure publiée doit provenir d’un script présent dans le dépôt et indiquer :
  - la commande exécutée ;
  - la version ou le commit testé ;
  - la date ;
  - l’environnement utile ;
  - les limites de l’expérience.
- Une valeur absente est notée « non mesuré », jamais estimée silencieusement.
- Les résultats bruts ne sont pas modifiés à la main.
- Les sources externes sont citées. Une information incertaine ou ancienne est signalée comme telle.
- Les sources de plus de six mois sont identifiées lors des états de l’art.

## Stack et style

- Python **3.11+**.
- FastAPI lorsque le serveur sera nécessaire.
- pytest pour les tests.
- Privilégier la bibliothèque standard et des modules petits.
- Ajouter des annotations de types aux fonctions publiques.
- Justifier toute nouvelle dépendance par un besoin concret.
- Documentation en français ; identifiants de code en anglais.
- Commenter le pourquoi d’un choix non évident, pas répéter le code.

## Organisation

- `docs/` : recherche, décisions et plans ;
- `bench/` : scripts et configurations de mesure ;
- `server/` : implémentation du serveur (pas encore créé) ;
- `examples/` : exemples reproductibles ;
- `tests/` : tests unitaires, tests d’intégration et fixtures.

## Tests

- Ajouter un test pour chaque comportement d’extraction ou de négociation.
- Vérifier au minimum :
  - le contenu principal conservé ;
  - le bruit retiré ;
  - la structure utile préservée ;
  - la provenance et les avertissements ;
  - l’absence d’effet de bord par défaut ;
  - les réponses aux différents en-têtes `Accept`.
- Les tests unitaires ne doivent pas dépendre du réseau.
- Les tests nécessitant un service externe sont isolés et explicitement identifiés.
- Une fixture tierce doit avoir une provenance et une licence documentées.

## Benchmarks

- Écrire le plan avant le code de mesure.
- Figer les versions des moteurs et des dépendances.
- Séparer les mesures sur captures locales des mesures sur pages en direct.
- Conserver les sorties brutes et les journaux nécessaires à la vérification.
- Ne pas mélanger les résultats d’un service hébergé et de sa version auto-hébergée.
- Ne pas conclure à partir d’un résultat isolé ou non reproductible.
- Les documents de résultats sont générés ou directement vérifiables à partir des sorties du banc.
- Ne pas modifier une grille de notation après avoir vu les résultats ; signaler ses défauts dans la conclusion.

## Sécurité

- Considérer le HTML, les métadonnées et les descriptions d’actions comme non fiables.
- Ne pas exécuter le JavaScript ou les actions d’une page pendant les tests d’extraction par défaut.
- Prévoir des limites de taille et de temps pour les entrées externes.
- Distinguer strictement lecture, description d’action et exécution.
- Ne jamais journaliser de secrets ou de données privées.

## Git

- Faire des commits petits et compréhensibles.
- Utiliser un message décrivant l’intention du changement.
- Vérifier le diff avant commit.
- Ne pas committer de secrets, de caches locaux ou de résultats non vérifiés.
- Ne pas pousser sans validation explicite.
