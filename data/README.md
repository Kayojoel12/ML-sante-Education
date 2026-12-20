# Données

## diabetes.csv — Pima Indians Diabetes (module A)
- Source officielle : https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database
  (origine : National Institute of Diabetes and Digestive and Kidney Diseases, via UCI).
- Copie publique utilisée (identique, sans compte Kaggle) :
  https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv
- 768 observations, 8 variables explicatives + cible `Outcome` (0/1).
- Population : femmes d'origine Pima, ≥ 21 ans. Données publiques, pédagogiques, anonymes.

Pour la re-télécharger :
```powershell
Invoke-WebRequest https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv -OutFile data/diabetes.csv
```
