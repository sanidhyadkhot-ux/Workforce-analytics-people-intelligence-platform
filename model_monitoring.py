import json
from config import PROJECT_ROOT

monitoring_plan = {
    "monthly_checks": [
        "Attrition rate by department",
        "High-risk employee count",
        "Model ROC AUC",
        "Feature drift",
        "Fairness and bias review",
        "HR action completion rate"
    ],
    "ethics_note": "People analytics outputs should support human review, not automatic employment decisions."
}

(PROJECT_ROOT / "monitoring" / "model_monitoring_plan.json").write_text(json.dumps(monitoring_plan, indent=2))
print("Model monitoring plan saved.")
