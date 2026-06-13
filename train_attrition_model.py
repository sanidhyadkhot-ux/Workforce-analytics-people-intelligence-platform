import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score, accuracy_score, precision_score, recall_score, f1_score
from config import GOLD_DIR, MODEL_DIR

df = pd.read_csv(GOLD_DIR / "people_360.csv")

features = [
    "tenure_years", "age", "annual_salary", "overtime_hours_avg",
    "engagement_score", "latest_performance_rating",
    "manager_change_last_12m", "promotion_last_2y",
    "training_courses", "internal_moves", "annual_payroll_cost"
]

X = df[features].fillna(0)
y = df["attrition_flag"].astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=42, stratify=y)

model = GradientBoostingClassifier(n_estimators=45, max_depth=2, random_state=42)
model.fit(X_train, y_train)

probs = model.predict_proba(X_test)[:, 1]
preds = (probs >= .5).astype(int)

metrics = {
    "roc_auc": round(float(roc_auc_score(y_test, probs)), 3),
    "accuracy": round(float(accuracy_score(y_test, preds)), 3),
    "precision": round(float(precision_score(y_test, preds, zero_division=0)), 3),
    "recall": round(float(recall_score(y_test, preds, zero_division=0)), 3),
    "f1": round(float(f1_score(y_test, preds, zero_division=0)), 3)
}

(MODEL_DIR / "attrition_model_metrics.json").write_text(json.dumps(metrics, indent=2))
print(metrics)
