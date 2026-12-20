# Projet IA n° 10 — Risque cardiaque et diabète : modèles explicables

Partie de **Joel Saa Kayo — rôle A : Diabète (Pima)**.

## Contenu
| Chemin | Rôle |
|---|---|
| `notebooks/01_diabetes.ipynb` | EDA, nettoyage, pipelines D-LR / D-RF, validation croisée, grille, test final, erreurs, limites |
| `src/preprocessing.py` | règle 0 → NaN utilisée dans les pipelines (doit rester importable pour recharger les modèles) |
| `data/diabetes.csv` | jeu Pima (voir `data/README.md`) |
| `models/D-LR.joblib`, `models/D-RF.joblib` | pipelines entraînés (créés par le notebook) |
| `models/diabetes_metadata.json` | classe positive, variables, paramètres, métriques, versions |
| `results/diabetes/` | figures, tableaux CV/test, indices du split, prédictions du test |
| `report/partie_A_diabete.docx` | partie « Diabète » du rapport commun (5 pages, chiffres identiques au notebook) |

## Lancer
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook notebooks/01_diabetes.ipynb
```
Ou sans interface : `jupyter nbconvert --to notebook --execute --inplace notebooks/01_diabetes.ipynb`

## Utiliser un modèle (module C / démo)
```python
import sys, joblib, pandas as pd
sys.path.insert(0, ".")            # racine du projet, pour src.preprocessing
model = joblib.load("models/D-RF.joblib")
row = pd.read_csv("data/diabetes.csv").drop(columns="Outcome").iloc[[0]]   # données brutes
print(model.predict(row), model.predict_proba(row)[:, 1])   # classe prédite, score du modèle
```
Le score n'est pas une probabilité clinique : prototype académique, sans validation médicale.
