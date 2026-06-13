# Power BI Measure Catalog

```DAX
Headcount = DISTINCTCOUNT(people_360[employee_id])

Attrition Rate =
DIVIDE(
    CALCULATE(DISTINCTCOUNT(people_360[employee_id]), people_360[attrition_flag] = 1),
    [Headcount]
)

High Risk Employees =
CALCULATE(
    DISTINCTCOUNT(people_360[employee_id]),
    people_360[attrition_risk_band] = "High"
)

Average Engagement = AVERAGE(people_360[engagement_score])

Average Time To Hire = AVERAGE(fact_recruitment_funnel[time_to_hire_days])

Internal Mobility Count = DISTINCTCOUNT(fact_internal_mobility[employee_id])
```
