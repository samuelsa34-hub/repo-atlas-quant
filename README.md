# Repo Atlas Quant · Marchés prédictifs

**[Télécharger le cours interactif Atlas-Quant.html](https://github.com/samuelsa34-hub/repo-atlas-quant/raw/refs/heads/main/Atlas-Quant.html)** · [Voir le fichier sur GitHub](Atlas-Quant.html)

Enregistre le fichier HTML puis ouvre-le dans un navigateur avec JavaScript activé. Si tu vois le code source, utilise le bouton de téléchargement du fichier sur GitHub. Les exercices fonctionnent hors ligne, sans installer Python.

Les neuf chapitres couvrent la valeur d’un contrat binaire, le carnet, le pricing des calls et puts, le score de Brier, les quinze modèles, les dix dépôts, l’installation, le code et un quiz corrigé. Les exemples sont fictifs et les frais sont paramétrables. Les captures montrent les simulateurs du cours.

**[Commencer ici · Guide pas à pas](GUIDE.md)**

[Guide des 15 modèles](modeles.md) · [Exemples Python](outils/modeles.py)

**10 projets pour étudier les marchés prédictifs** · Revue documentaire du 15 décembre 2026

[Publication de @xmkpan](https://x.com/xmkpan/status/2132381841785323903) · [Polymarket](https://polymarket.com/) · [Données JSON](catalogue.json) · [Tableau CSV](catalogue.csv)

Les noms proviennent de la transcription fournie. Chaque lien renvoie au dépôt original dont le README a servi à la fiche. Le lien officiel remplace le lien de parrainage tronqué. Cette sélection ne reprend ni code tiers ni données. Les versions, les prix et les licences peuvent changer. Les commandes indiquées sont des repères documentaires, sans audit ni exécution des logiciels tiers.

**France** — [Polymarket](https://docs.polymarket.com/api-reference/geoblock) indique que seules les clôtures sont permises sur son interface et son API. Ce projet fonctionne hors ligne, sans compte, sans clé et sans transmission d’ordres.

## Répertoire

| Nº | Dépôt et auteur | Usage | Licence affichée |
|---|---|---|---|
| 01 | [recogardtech/AutoPilotPM](https://github.com/recogardtech/AutoPilotPM) | Agent IA | MIT |
| 02 | [Jon-Becker/prediction-market-analysis](https://github.com/Jon-Becker/prediction-market-analysis) | Historique | MIT |
| 03 | [evan-kolberg/prediction-market-backtesting](https://github.com/evan-kolberg/prediction-market-backtesting) | Backtesting | Plusieurs licences · MIT, GPL-3.0, LGPL-3.0 à vérifier par composant |
| 04 | [ent0n29/polybot](https://github.com/ent0n29/polybot) | Analyse des portefeuilles | MIT |
| 05 | [tarpboi/Prediction-Markets-Trading-Bot-Toolkits](https://github.com/tarpboi/Prediction-Markets-Trading-Bot-Toolkits) | Automatisation | MIT |
| 06 | [lihanyu81/polymarket_lp_tool](https://github.com/lihanyu81/polymarket_lp_tool) | Liquidité | Licence non identifiée |
| 07 | [caiovicentino/polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server) | Interface Claude | MIT |
| 08 | [yangyuan-zhen/PolyWeather](https://github.com/yangyuan-zhen/PolyWeather) | Météo | AGPL-3.0 uniquement depuis le 30 mars 2026 |
| 09 | [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | Recherche multi-agents | Apache-2.0 |
| 10 | [aarora4/Awesome-Prediction-Market-Tools](https://github.com/aarora4/Awesome-Prediction-Market-Tools) | Annuaire | Licence non identifiée |

## Première étude sur Mac, Windows ou Linux

**Question** — Des prévisions météo datées font-elles mieux que le prix du contrat à heure fixe ?

1. Avec **02**, relever les contrats déjà résolus, leur règle de règlement et leur identifiant. Avec **08**, récupérer les prévisions qui étaient effectivement publiées à l’heure retenue. Exclure les cas ambigus et compter les exclusions.
2. Séparer les dates de développement des dates de test. Garder tous les seuils d’une même ville et d’une même journée dans le même groupe. Geler les paramètres avant le test.
3. Comparer une probabilité du modèle et une probabilité de référence observée au même instant. Pour un carnet exploitable, on peut retenir le milieu de la meilleure fourchette comme référence et conserver les deux côtés séparément.
4. Lancer `python3 outils/brier.py exemple.csv` à la racine (Windows avec le lanceur Python, `py outils/brier.py exemple.csv`). Python 3.9+ suffit. Les quatre lignes sont fictives. Pour chaque événement binaire, le score de Brier est le carré de la différence entre probabilité et résultat. Une moyenne plus faible est meilleure.
5. Avec **03**, étudier séparément la faisabilité des exécutions simulées avec les prix acheteur et vendeur, les volumes, les frais et la latence. Une meilleure prévision ne garantit aucun profit. Éviter de compter les contrats corrélés comme des observations indépendantes.

## Fiches techniques

Les indications de licence concernent le code affiché à la date de lecture. Vérifier les fichiers de licence de la version retenue, les conditions des données et des API. Pour 06 et 10, conserver le lien et demander les conditions avant toute redistribution.

### 01 · [recogardtech/AutoPilotPM](https://github.com/recogardtech/AutoPilotPM)

**Node.js 22+, Python selon les modules**

Après revue du code, utiliser `npm install` puis `npm run build` dans une sandbox.

Demander un résumé du carnet et vérifier les niveaux cités à la main. Le terminal peut lancer des commandes. Ne lui donner aucun secret.

### 02 · [Jon-Becker/prediction-market-analysis](https://github.com/Jon-Becker/prediction-market-analysis)

**Python 3.9+, uv, Parquet**

`uv sync` installe les dépendances. `make setup` télécharge et extrait 36 Gio compressés. Prévoir davantage de place après extraction.

Contrôler la disponibilité des horodatages et des identifiants de contrats. Les transactions seules ne permettent pas de reconstruire la file des ordres.

### 03 · [evan-kolberg/prediction-market-backtesting](https://github.com/evan-kolberg/prediction-market-backtesting)

**Python 3.13, Rust, NautilusTrader**

Pour la version 4.1 alpha, lancer `make install` puis `make native-develop`. Voir la section Setup avant `make backtest`.

Rejouer les carnets sur une période réservée. Vérifier la compatibilité des données du projet 02 avant import. Comparer les résultats avec et sans latence.

### 04 · [ent0n29/polybot](https://github.com/ent0n29/polybot)

**Java 21, Maven 3.8+, Docker Compose, Python 3.11+**

Commencer par les scripts de recherche. Examiner les services Docker et les profils Spring avant tout démarrage.

Former une cohorte à une date passée et inclure les portefeuilles devenus inactifs. Vérifier si la performance subsiste hors échantillon.

### 05 · [tarpboi/Prediction-Markets-Trading-Bot-Toolkits](https://github.com/tarpboi/Prediction-Markets-Trading-Bot-Toolkits)

**Rust, Cargo**

Lire le manifeste puis utiliser `cargo check` dans un environnement isolé pour contrôler la compilation sans lancer le bot.

Le mainteneur présente le copy trading comme prêt et neuf autres stratégies en développement. Tester sur papier le décalage entre un signal et sa réception.

### 06 · [lihanyu81/polymarket_lp_tool](https://github.com/lihanyu81/polymarket_lp_tool)

**Rust expérimental, Python historique**

Examiner le dossier `rust_mm_bot` et son manifeste Cargo. Conserver la version Python comme référence.

Simuler les remplacements sur carnet enregistré. Ventiler récompenses, spread, frais et pertes liées aux mouvements du marché.

### 07 · [caiovicentino/polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)

**Python 3.10+, MCP**

Examiner le script avant utilisation. Le dépôt documente `./install.sh --demo` pour une consultation sans portefeuille.

Comparer les réponses de Claude à une capture datée du carnet. Vérifier que seules les fonctions de lecture sont exposées.

### 08 · [yangyuan-zhen/PolyWeather](https://github.com/yangyuan-zhen/PolyWeather)

**Docker Compose, SQLite, interface npm**

Lire la configuration des services et des volumes puis examiner `docker compose config` sans secrets.

Associer le contrat à la station de résolution. Conserver le fuseau, les arrondis et la date de diffusion de chaque prévision pour éviter toute information future.

### 09 · [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)

**CLI npm, API Tauric**

La documentation propose `npm i -g @tauric/tradingagents` et requiert une clé Tauric. Vérifier les coûts avant utilisation.

Comparer la prévision collective à une référence simple sur les mêmes données datées. Ce cadre généraliste nécessite une adaptation aux contrats binaires.

### 10 · [aarora4/Awesome-Prediction-Market-Tools](https://github.com/aarora4/Awesome-Prediction-Market-Tools)

**Markdown**

Lire directement le README. Aucune installation nécessaire pour parcourir la liste.

Chercher des sources de carnets historiques. Contrôler la couverture, les tarifs et les licences de chaque ressource avant intégration.

## Maintenance

Pour analyser une nouvelle liste de liens complets, utiliser `python3 outils/indexer.py post.txt`. Les fichiers extraction.md et extraction.json sont des candidats à vérifier manuellement. Le script ne modifie pas le catalogue validé et ne résout pas les liens abrégés.
