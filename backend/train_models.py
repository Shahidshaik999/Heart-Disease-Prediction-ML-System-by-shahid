# backend/train_models.py

import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import joblib
import json
from pathlib import Path

# ---------- 1. LOAD DATA ----------
DATA_PATH = Path(__file__).parent / "data" / "heart.csv"
df = pd.read_csv(DATA_PATH)

# change this if your target column has a different name
TARGET_COL = "target"

X = df.drop(TARGET_COL, axis=1)
y = df[TARGET_COL]

numeric_cols = [col for col in X.columns if X[col].dtype != "object"]
cat_cols = [col for col in X.columns if X[col].dtype == "object"]

# standardized pipeline (for linear models / distance based models)
preprocess_standardized = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ]
)

# raw features pipeline (for tree-based models)
preprocess_raw = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numeric_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ]
)

models = {
    "Logistic Regression": (
        LogisticRegression(max_iter=1000),
        preprocess_standardized,
    ),
    "K-Nearest Neighbors": (
        KNeighborsClassifier(n_neighbors=5),
        preprocess_standardized,
    ),
    "Support Vector Machine": (
        SVC(probability=True),
        preprocess_standardized,
    ),
    "Decision Tree": (
        DecisionTreeClassifier(max_depth=5),
        preprocess_raw,
    ),
    "Random Forest": (
        RandomForestClassifier(
            n_estimators=300,
            random_state=42,
        ),
        preprocess_raw,
    ),
}

results = {}

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

best_model_name = None
best_auc = -1.0
best_pipe = None

for name, (clf, pre) in models.items():
    pipe = Pipeline(steps=[("pre", pre), ("clf", clf)])
    pipe.fit(X_train, y_train)

    y_pred = pipe.predict(X_test)
    y_prob = pipe.predict_proba(X_test)[:, 1]

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)

    cv_scores = cross_val_score(pipe, X, y, cv=5, scoring="accuracy")
    cv_acc = cv_scores.mean()

    results[name] = {
        "accuracy": round(acc * 100, 2),
        "precision": round(prec * 100, 2),
        "recall": round(rec * 100, 2),
        "f1": round(f1 * 100, 2),
        "auc": round(auc * 100, 2),
        "cv_accuracy": round(cv_acc * 100, 2),
    }

    print(f"{name}: AUC={auc:.3f}, ACC={acc:.3f}, CV_ACC={cv_acc:.3f}")

    if auc > best_auc:
        best_auc = auc
        best_model_name = name
        best_pipe = pipe

print("\nBest model:", best_model_name, "AUC:", round(best_auc, 3))

# ---------- 4. SAVE BEST MODEL ----------
OUT_DIR = Path(__file__).parent
joblib.dump(best_pipe, OUT_DIR / "model.joblib")

# ---------- 5. SAVE METRICS FOR FRONTEND ----------
with open(OUT_DIR / "metrics.json", "w") as f:
    json.dump(results, f, indent=2)

print("Saved model.joblib and metrics.json in", OUT_DIR)
