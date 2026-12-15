# Quinze modèles pour un laboratoire quantitatif

[Retour au catalogue](README.md) · [Démonstrations Python](outils/modeles.py)

Les numéros de cette page correspondent aux modèles, indépendamment du classement des dépôts. Les exemples utilisent des paramètres fixés pour rendre le calcul vérifiable. Seuls les trois classifieurs sont entraînés, sur données synthétiques. Les autres démonstrations illustrent une équation ou une étape, sans estimer les paramètres sur un marché réel.

## Reproduire les calculs

Depuis le dossier du projet, avec Python 3.11 ou 3.12 sur macOS ou Linux, dans un environnement virtuel vide, exécuter les commandes suivantes. Sous Windows, remplacer python3 par py, puis utiliser le python de l’environnement activé.

```sh
python3 -m pip install -r requirements.txt
python3 outils/modeles.py
```

Chaque ligne donne le numéro du modèle et la grandeur précisée ci-dessous. Le script s’arrête si un contrôle échoue. Les scores des classifieurs dépendent des versions. Ils ne mesurent aucune performance sur Polymarket.

## Par où commencer sur un contrat météo ?

**Prévoir le résultat** avec les modèles 06, 07 et 09, en séparant les journées de résolution. Construire les variables uniquement avec les prévisions disponibles à l’heure retenue. Comparer les probabilités calibrées avec le score de Brier du catalogue. Un SVM brut produit une marge, qui nécessite une calibration sur une période intermédiaire distincte.

**Étudier le carnet** avec 03, 05 et 11. Le mouvement du milieu de fourchette dans les prochaines secondes et la température à la clôture sont deux cibles différentes. Une bonne prévision de l’une ne valide pas l’autre.

**Mesurer les coûts** avec 12 et 15 seulement si des historiques de profondeur et d’exécution permettent d’estimer les paramètres. Sur un carnet mince, commencer par calculer le coût visible niveau par niveau.

## Équations et contrôles

| Nº et modèle | Calcul et données | Résultat de l’exemple et test sur données réelles |
|---|---|---|
| 01 · VECM | Δxₜ = αβᵀxₜ₋₁ + Σ ΓᵢΔxₜ₋ᵢ + εₜ. Les colonnes de β décrivent les équilibres, α les ajustements. | L’écart passe de 2 à 1,4. Tester le rang de cointégration et les ruptures. Éviter les contrats complémentaires dont la somme est imposée. |
| 02 · Facteur dynamique | xₜ = Λfₜ + εₜ et fₜ = Afₜ₋₁ + uₜ. Standardiser le panel sur la période d’apprentissage. | La seconde série vaut −0,20 en prévision. Comparer l’erreur hors échantillon à celle d’un modèle par série. |
| 03 · Micro-prix de Stoikov | Estimer une correction conditionnelle du milieu de fourchette à partir du spread et du déséquilibre. Dans le cas simplifié du script, g = (I−Q)⁻¹Rδ, avec Q pour les transitions sans saut et R pour les sauts δ. | 0,504286 pour un milieu à 0,50. La correction après le premier saut est nulle en moyenne par hypothèse. Comparer au milieu simple et au milieu pondéré par les tailles, distinct du modèle complet. |
| 04 · Ornstein–Uhlenbeck | dX = κ(μ−X)dt + σdW avec κ positif. Demi-vie = ln(2)/κ. | 2,77 jours pour κ = 0,25 par jour. Estimer sur un écart stationnaire et vérifier la stabilité du niveau moyen. |
| 05 · EWMA | vₜ₊₁ = λvₜ + (1−λ)rₜ² pour des rendements centrés. Volatilité = √v. | 1,2166 % sur une période. Comparer plusieurs λ en validation temporelle. Pour des prix proches de zéro, documenter le choix entre variations en points et rendements. |
| 06 · Forêt aléatoire | Moyenne des probabilités estimées par des arbres diversifiés. Variables possibles — prévisions, horizon et dispersion des sources. | 72 % de classifications correctes sur 150 cas fictifs. Comparer à la fréquence de base et mesurer la calibration par tranche. |
| 07 · GBDT | Fₘ = Fₘ₋₁ + ηhₘ. Chaque arbre ajuste le gradient négatif de la perte. | 69,33 % sur les mêmes cas. Régler la profondeur et le nombre d’arbres avant de consulter la période de test. |
| 08 · Markowitz | Maximiser μᵀw − γwᵀΣw/2 sous contraintes. Cas du script — variance minimale à budget unitaire, w proportionnel à Σ⁻¹1. | 69,23 % sur le premier actif fictif. Tester des scénarios de pertes conjointes et les contraintes par événement. |
| 09 · SVM | Minimiser ½‖w‖² + CΣξᵢ sous contraintes de marge. Le noyau RBF permet une séparation non linéaire. | 72 % de classifications correctes. Ajuster la normalisation sur le passé et tester la sensibilité à C et au noyau. |
| 10 · DCC-GARCH | Après estimation des variances GARCH, standardiser les résidus z. Qₜ = (1−a−b)Q̄ + azₜ₋₁zₜ₋₁ᵀ + bQₜ₋₁. Normaliser Q en corrélations. | Corrélation −0,053671. Vérifier a et b positifs ou nuls, a+b inférieur à 1 et la positivité de la covariance. |
| 11 · Kalman | Marche aléatoire bruitée. Gain K = P⁻/(P⁻+R). Mise à jour x = x⁻ + K(y−x⁻). P⁻ mesure l’incertitude avant observation, R le bruit de mesure. | 0,52 après observation de 0,56. Vérifier que le filtre utilise seulement le passé. Pour des probabilités, envisager une échelle logit. |
| 12 · Impact en racine carrée | Impact relatif ≈ Yσ√(q/V). Calibrer Y, volatilité σ et volume V sur le même horizon. | 16 points de base. Quadrupler q double l’impact prévu. Vérifier ce comportement par tranche de participation réelle. |
| 13 · Black–Litterman | π = δΣw. Avec T = τΣ, rendement postérieur = π + TPᵀ(PTPᵀ+Ω)⁻¹(q−Pπ). P décrit les vues, q leurs valeurs et Ω leur incertitude. | 5 % pour une vue à 6 % et un a priori à 4 %. Tester la convergence vers l’a priori quand Ω augmente. Justifier les poids de référence. |
| 14 · HMM | Probabilité filtrée proportionnelle à (pₜ₋₁A) ⊙ Lₜ, où A est la matrice de transition et L les vraisemblances par régime. | 68,85 % pour le deuxième état. Comparer les régimes sur plusieurs initialisations. Réserver le lissage rétrospectif au diagnostic. |
| 15 · Almgren–Chriss | Minimiser coût espéré + λ × variance du coût. Cas discret simplifié sur huit intervalles, Σ(Δx)² + ρΣx² pour un inventaire de 1 à 0. | 27,43 % exécutés sur le premier intervalle fictif. À pénalité de risque nulle, la trajectoire redevient uniforme à 12,5 % par intervalle. |

## Lectures techniques

- [Stoikov · Micro-prix](https://papers.ssrn.com/sol3/Delivery.cfm?abstractid=2970694)
- [Statsmodels · Filtre de Kalman](https://github.com/statsmodels/statsmodels/blob/main/statsmodels/tsa/statespace/kalman_filter.py)
- [Scikit-learn · Forêts et boosting](https://scikit-learn.org/stable/auto_examples/ensemble/plot_forest_hist_grad_boosting_comparison.html)
- [Stata · DCC-GARCH](https://www.stata.com/manuals/tsmgarchdcc.pdf#page=5)
- [PyPortfolioOpt · Portefeuilles et vues](https://pyportfolioopt.readthedocs.io/en/latest/)
- [Almgren et Chriss · Exécution optimale](https://citeseerx.ist.psu.edu/document?doi=f93c86a40e38465762397b66bea99ceaec6fdf94&repid=rep1&type=pdf#page=1)
- [Processus OU et demi-vie](https://ris.utwente.nl/ws/files/6039503/thesis_He.pdf#page=73)
- [Cambridge · Modèles de Markov cachés](https://www.cambridge.org/core/books/abs/data-modeling-for-the-sciences/hidden-markov-models/2CEDBCA2B85541AE0E915EFB1DE43A56)
- [RiskMetrics · EWMA](https://cpoli.github.io/financialkit/api/gallery/time_series/volatility/plot_06_riskmetrics_ewma.html)
- [CFM · Impact et liquidité](https://www.cfm.com/wp-content/uploads/2022/12/76-2011-anomalous-price-impact-and-the-critical-nature-of-liquidity-in-financial-markets.pdf#page=2)
