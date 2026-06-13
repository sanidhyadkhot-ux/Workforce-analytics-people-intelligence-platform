import pandas as pd
import numpy as np
from config import GOLD_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "people_360.csv")

export = df[[
    "employee_id", "department", "job_level", "location", "engagement_score",
    "latest_performance_rating", "attrition_probability", "attrition_risk_band",
    "recommended_people_action"
]].copy()

export["case_priority"] = np.select(
    [
        export["attrition_risk_band"] == "High",
        export["attrition_risk_band"] == "Medium"
    ],
    ["P1 - HRBP Review", "P2 - Manager Follow Up"],
    default="P3 - Monitor"
)

export.to_csv(PROJECT_ROOT / "hr_exports" / "attrition_risk_action_list.csv", index=False)
print("HR action export saved.")
