# De la première installation à une étude reproductible

[Catalogue des 10 dépôts](README.md) · [Fiches des 15 modèles](modeles.md) · [Données d’essai](exemple.csv)

**Objectif de la première séance** — comparer deux prévisions d’un même événement, comprendre le score obtenu puis reproduire quinze calculs. Le projet ne demande ni portefeuille, ni compte de courtage, ni clé d’API. Il ne contient aucun connecteur de passage d’ordres. Une connexion Internet sert à télécharger le projet et les dépendances. Les calculs fonctionnent ensuite hors ligne.

## 1. Choisir la plateforme

| Besoin | Plateforme | Première action |
|---|---|---|
| Lire les fiches depuis un iPhone | GitHub dans Safari | Ouvrir le README, puis le guide des modèles. Les commandes suivantes se lancent sur ordinateur. |
| Faire les calculs sur Mac | Terminal, [Python](https://www.python.org/downloads/) et [VS Code](https://code.visualstudio.com/) facultatif | Choisir Python 3.12. Dans VS Code, ouvrir le dossier extrait puis le terminal intégré. |
| Explorer les dix outils | GitHub | Dans le catalogue, suivre un lien original puis lire le README et la licence de la version étudiée. |
| Étudier les historiques | Prediction Market Analysis, dépôt 02 | Lire le schéma des marchés et des transactions avant de télécharger des données. |
| Rejouer un carnet | Prediction Market Backtesting, dépôt 03 | Lire Setup et vérifier le format du fournisseur avant toute conversion. |
| Étendre la recherche aux actions américaines | [QuantConnect Research](https://www.quantconnect.com/docs/v2/cloud-platform/research/getting-started) | Ouvrir un notebook de recherche Python dans un projet séparé. Pour un premier essai, recopier la fonction scores et lui fournir les quatre observations d’exemple. |
| Étudier la résolution d’un marché | [Polymarket](https://polymarket.com/) | Lire la règle, la date de clôture et la source du résultat. Vérifier les [restrictions géographiques](https://docs.polymarket.com/api-reference/geoblock). |

Le parcours local suffit pour toutes les démonstrations. Les logiciels tiers sont indépendants. Le projet ne synchronise ni Polymarket ni QuantConnect. Ne transmettre aucune clé à un assistant ou à un dépôt.

## 2. Récupérer le projet

Sur GitHub, ouvrir **Code → Download ZIP**, décompresser puis ouvrir le dossier qui contient README.md et exemple.csv. Sur Mac, taper `cd ` suivi d’un espace dans Terminal puis glisser ce dossier dans la fenêtre et valider. Sur Windows, ouvrir le dossier dans l’Explorateur et choisir **Ouvrir dans le terminal**.

Avec Git, on peut aussi utiliser ces commandes une fois le dépôt publié.

```sh
git clone https://github.com/samuelsa34-hub/repo-atlas-quant.git
cd repo-atlas-quant
```

## 3. Faire le premier calcul sans dépendances

Sur Mac et Linux, utiliser les commandes suivantes.

```sh
python3.12 --version
python3.12 outils/brier.py exemple.csv
```

Sous Windows, utiliser PowerShell.

```powershell
py -3.12 --version
py -3.12 outils/brier.py exemple.csv
```

La sortie attendue est `4 observations | modèle 0.138125 | marché 0.171250`.

Pour la ligne A, l’événement arrive. Le modèle avait annoncé 70 %, ce qui donne (0,70 − 1)² = 0,09. Le marché donnait 60 %, soit (0,60 − 1)² = 0,16. Le script calcule ces erreurs pour chaque ligne puis en fait la moyenne. **Un score plus faible est meilleur.** Le modèle obtient ici 0,033125 point de moins sur quatre exemples fictifs. Ces données ne permettent aucune conclusion sur sa rentabilité.

## 4. Installer les dépendances et lancer les 15 exemples

Créer un [environnement Python isolé](https://docs.python.org/fr/3/library/venv.html). En utilisant directement son interpréteur, on évite de modifier les autres projets et les politiques PowerShell.

**macOS et Linux**

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python outils/modeles.py
.venv/bin/python verifier.py
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe outils\modeles.py
.\.venv\Scripts\python.exe verifier.py
```

Le script produit quinze lignes numérotées. La ligne 04 donne la demi-vie d’un écart, environ 2,77 jours. La ligne 12 mesure un impact hypothétique de 0,0016, soit 16 points de base. Les unités changent selon les modèles. Lire la [fiche correspondante](modeles.md) avant de comparer des valeurs. Le vérificateur doit finir par « Vérifications réussies ».

## 5. Remplacer les données fictives

Créer un sous-dossier local nommé `mes_donnees`, ignoré par Git. Y placer un CSV UTF-8 séparé par des virgules avec un point décimal. Copier les noms de colonnes à l’identique.

```csv
id,modele,marche,resultat
stationA-jour1-seuil1,0.70,0.60,1
stationB-jour2-seuil2,0.25,0.40,0
```

- **id** identifie un contrat unique. Conserver une observation par contrat pour le premier essai.
- **modele** contient la probabilité de « Oui » entre 0 et 1 calculée avant résolution.
- **marche** contient une estimation de référence à la même heure pour la même issue. Documenter séparément les prix acheteur et vendeur si leur moyenne sert de référence.
- **resultat** vaut 1 pour « Oui » et 0 pour « Non ». Isoler les cas annulés, non résolus ou ambigus.

Sur Mac, lancer `python3.12 outils/brier.py mes_donnees/test.csv`. Sous Windows, remplacer `python3.12` par `py -3.12`. Garder à part la source, la date de collecte en UTC, l’heure de prévision, les règles et la preuve de résolution. Le script ne vérifie pas la chronologie ni la provenance.

## 6. Passer à un cas météo

1. Choisir une ville, sa station et une heure d’observation fixe. Relever les règles d’arrondi et le fuseau. Utiliser **08 PolyWeather** pour identifier les sources pertinentes.
2. Examiner un petit extrait de **02**. Rapprocher chaque contrat de la prévision effectivement diffusée avant l’heure choisie. Documenter tout échec de rapprochement. Un export Parquet brut exige une conversion avant le calcul du score.
3. Séparer les dates en apprentissage, validation et test final, dans cet ordre. Regrouper les seuils d’une même ville et d’un même jour. Entraîner un modèle simple, puis essayer forêt aléatoire et boosting. Garder les données de test hors des réglages.
4. Exporter les probabilités des dates de test au format précédent. Comparer les scores par mois et par horizon. Vérifier si l’avantage persiste en retirant successivement chaque ville.
5. Pour une simulation d’exécution, récupérer des instantanés ou mises à jour de carnet compatibles avec **03**. Ajouter frais, latence, volumes disponibles et ordres partiellement exécutés. Sans carnet, limiter la conclusion à la qualité des prévisions.

## 7. Choisir les autres outils au bon moment

| Dépôt | Quand l’ouvrir | Travail à réaliser avant toute intégration |
|---|---|---|
| 01 AutoPilotPM | Pour étudier un agent conversationnel | Comparer un résumé avec le carnet enregistré, en simulation et sans secrets. |
| 04 Polybot | Quand on dispose d’un historique de portefeuilles | Fixer la cohorte avant la période de test. Conserver les portefeuilles inactifs. |
| 05 Toolkits | Pour étudier le délai de réplication | Simuler un retard et contrôler les fonctionnalités réellement présentes dans la version choisie. |
| 06 LP Tool | Pour analyser la liquidité | Rejouer les remplacements en simulation et séparer récompenses, frais et pertes de sélection adverse. |
| 07 MCP | Pour une interface de lecture avec Claude | Examiner les permissions et conserver uniquement les outils de lecture en mode démo. |
| 09 TradingAgents | Pour comparer plusieurs analyses | Donner aux agents la même information datée et mesurer leur apport face à une référence unique. |
| 10 Awesome | Pour chercher une donnée manquante | Vérifier couverture, droit d’utilisation, coût et fréquence de mise à jour. |

## 8. Résoudre les erreurs courantes

| Symptôme | Action |
|---|---|
| Python introuvable | Installer Python 3.12 puis rouvrir le terminal. Si python3 indique déjà 3.12, il peut remplacer python3.12. |
| Fichier introuvable | Avec `ls` ou `Get-ChildItem`, vérifier que le dossier courant contient exemple.csv. |
| Module sklearn absent | Refaire l’installation avec le Python du dossier .venv et lancer le script avec ce même interpréteur. |
| Colonne manquante | Vérifier la première ligne du CSV et remplacer le séparateur point-virgule par une virgule à l’export. |
| Identifiant ou résultat invalide | Chercher les doublons, les identifiants vides et les résultats autres que 0 ou 1. |

Pour conserver une expérience, noter la date, la version du code, les périodes retenues, les exclusions et les résultats. Garder les données sous licence hors du dépôt.
