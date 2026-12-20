"""Prétraitement partagé — module Diabète (Pima).

Ce module est importé par le notebook 01_diabetes.ipynb ET doit être
importable au moment de recharger les pipelines sauvegardés (joblib),
car la fonction `zeros_to_nan` fait partie du pipeline.
"""
import numpy as np
import pandas as pd

# Colonnes Pima où un zéro est physiologiquement impossible -> valeur manquante.
# Pregnancies = 0 reste une vraie valeur ; Outcome n'est jamais dans X.
PIMA_ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]

PIMA_FEATURES = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age",
]
PIMA_TARGET = "Outcome"


def zeros_to_nan(X):
    """Règle fixe et déterministe : 0 -> NaN sur les colonnes suspectes.

    Aucune statistique n'est apprise ici (pas de fuite de données) ;
    l'imputation qui suit dans le pipeline est, elle, ajustée sur le train.
    """
    X = pd.DataFrame(X, columns=PIMA_FEATURES).copy()
    X[PIMA_ZERO_AS_MISSING] = X[PIMA_ZERO_AS_MISSING].replace(0, np.nan)
    return X
