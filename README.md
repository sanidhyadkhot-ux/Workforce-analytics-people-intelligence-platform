# Workforce Analytics + People Intelligence Platform

![Project](https://img.shields.io/badge/Project-Workforce%20Analytics-blue)
![Focus](https://img.shields.io/badge/Focus-HR%20Analytics%20%7C%20People%20Data%20%7C%20BI-green)
![AI](https://img.shields.io/badge/AI-Employee%20Attrition%20Prediction-purple)
![Portfolio](https://img.shields.io/badge/Status-Master's%20Level%20Portfolio%20Project-orange)

## Overview

This is a master's-level portfolio project built to practise and demonstrate **People Data Analytics, Workforce Planning, HR Reporting and Employee Attrition Prediction**.

The project combines five common HR data domains:

- Employees
- Recruitment
- Performance
- Payroll
- Training

It creates a unified **People 360** analytics layer and produces dashboard-ready outputs for workforce reporting, attrition analysis, diversity insights, hiring funnel performance, internal mobility, time-to-hire and people risk intelligence.

This project is especially relevant for People Data Analyst, Reporting Analyst, HR Analytics, Workforce Planning and BI Analyst roles.

---

## Why I Built This Project

I built this project because people analytics is one of the most practical applications of data analytics in modern organisations.

Many HR teams need better visibility into:

- Workforce headcount
- Attrition risk
- Diversity representation
- Recruitment funnel performance
- Payroll cost trends
- Training participation
- Internal mobility
- Time-to-hire
- Employee engagement and performance

The goal of this project is to show how HR data can be turned into useful insights for workforce decision-making.

---

## Business Problem

In many organisations, workforce data is spread across different systems such as HRIS, payroll, recruitment platforms, learning systems and performance management tools.

Because of this fragmentation, HR and business leaders may struggle to answer:

- Which departments have the highest attrition risk?
- Which employees may need retention support?
- How long does it take to hire across departments?
- Which recruitment sources deliver the most hires?
- Is the organisation improving internal mobility?
- Are training investments aligned with workforce needs?
- What is the workforce composition across gender, location and level?
- Which employee groups need more development or engagement support?

This project addresses these questions by creating a People Intelligence Platform.

---

## Solution Summary

```text
Employees
Recruitment
Performance
Payroll
Training
Internal Mobility
        |
        v
Bronze Layer
        |
        v
Silver Cleaned HR Data
        |
        v
Gold People 360
        |
        v
Attrition Prediction Model
        |
        v
Power BI Dashboard Mockups
        |
        v
HR Action Export
```

---

## Key Outcomes

The project produces:

- `people_360.csv`
- Attrition prediction scores
- Attrition risk bands
- HR action export list
- Recruitment funnel analytics
- Diversity analytics
- Internal mobility analytics
- Time-to-hire analysis
- Payroll cost views
- Training participation analytics
- Power BI dashboard mockups

---

## Data Domains

| Domain | Description |
|---|---|
| Employees | Employee demographics, department, level, location, tenure, engagement and status |
| Recruitment | Requisitions, source channels, funnel counts, hires and time-to-hire |
| Performance | Performance ratings, potential ratings and goal completion |
| Payroll | Base pay, overtime, bonus and payroll cost |
| Training | Course completions, training hours and learning participation |
| Internal Mobility | Promotions, lateral moves, secondments and role changes |

---

## People 360 Features

The main Gold output is:

```text
data/gold/people_360.csv
```

It includes:

- Department
- Job level
- Location
- Employment type
- Gender
- Ethnicity group
- Age
- Tenure
- Engagement score
- Performance rating
- Payroll cost
- Training history
- Internal mobility
- Promotion status
- Manager change indicator
- Attrition probability
- Attrition risk band
- Recommended people action

---

## Analytics Areas

### 1. Attrition Analytics

Identifies employee groups with higher probability of leaving.

Outputs:

```text
outputs/charts/attrition_risk_distribution.png
outputs/charts/attrition_by_department.png
models/attrition_model_metrics.json
models/attrition_driver_importance.csv
```

### 2. Diversity Analytics

Analyses workforce representation across gender, ethnicity, department, location and job level.

Output:

```text
outputs/charts/diversity_gender_distribution.png
```

### 3. Hiring Funnel Analytics

Tracks recruitment funnel performance from applications to hires.

Metrics:

- Applications
- Screened candidates
- Interviews
- Offers
- Hires
- Conversion rates
- Time-to-hire
- Source channel performance

Output:

```text
outputs/charts/hiring_funnel_by_source.png
```

### 4. Internal Mobility

Tracks promotions, lateral moves, secondments and role changes.

Output:

```text
outputs/charts/internal_mobility.png
```

### 5. Workforce Planning

Supports workforce planning through:

- Headcount by department
- Headcount by level
- Attrition risk by department
- Payroll cost by function
- Training investment
- Hiring pipeline health

---

## AI Component: Employee Attrition Prediction

The project includes an attrition prediction workflow.

### Target

```text
attrition_flag
```

### Features

```text
tenure_years
age
annual_salary
overtime_hours_avg
engagement_score
latest_performance_rating
manager_change_last_12m
promotion_last_2y
training_courses
internal_moves
annual_payroll_cost
```

### Model Output

```text
attrition_probability
attrition_risk_band
recommended_people_action
```

### Example Actions

| Risk | Recommended Action |
|---|---|
| High risk + strong performer | Manager retention conversation + career pathway |
| High risk | Engagement check-in + workload review |
| Medium risk | Development plan + training recommendation |
| Low risk | Maintain engagement |

---

## Power BI Dashboard Mockups

Included in:

```text
outputs/dashboard_mockups/
```

Dashboards:

- `workforce_overview_dashboard.png`
- `recruitment_dashboard.png`
- `diversity_mobility_dashboard.png`
- `people_risk_dashboard.png`

Dashboard pages:

1. Workforce Overview
2. Recruitment Funnel
3. Diversity & Inclusion
4. Internal Mobility
5. Payroll & Workforce Cost
6. People Risk Intelligence

---

## Repository Structure

```text
workforce-analytics-people-intelligence-platform
├── README.md
├── PROJECT_SUMMARY.md
├── requirements.txt
├── architecture/
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── docs/
├── notebooks/
├── outputs/
│   ├── charts/
│   └── dashboard_mockups/
├── powerbi/
├── sql/
├── src/
├── models/
├── monitoring/
└── hr_exports/
```

---

## How to Run

```bash
pip install -r requirements.txt
python src/build_people360.py
python src/train_attrition_model.py
python src/create_hr_action_export.py
python src/model_monitoring.py
```

---

## Skills Demonstrated

This project demonstrates:

- People analytics
- HR reporting
- Workforce planning
- BI dashboard design
- Python data analysis
- SQL modelling
- Feature engineering
- Employee attrition prediction
- Diversity analytics
- Recruitment funnel analytics
- Time-to-hire analysis
- Internal mobility analytics
- Business recommendation writing

---

## Business Recommendations

1. Prioritise retention conversations for high-risk employees with strong performance ratings.
2. Review departments with high attrition probability and low engagement scores.
3. Reduce time-to-hire by analysing bottlenecks by source and department.
4. Improve internal mobility by increasing lateral move and promotion pathways.
5. Monitor diversity representation across leadership levels.
6. Link training participation to performance and retention outcomes.
7. Use HR action exports to support HRBP and manager follow-up.

---

## What I Learned

Through this project, I practised:

- Building a people analytics data model
- Combining HR, payroll, recruitment, performance and training data
- Creating workforce KPIs
- Designing attrition prediction features
- Translating model outputs into HR actions
- Creating dashboard-ready datasets and mockups
- Structuring a GitHub portfolio project professionally

---

## Resume Summary

**Workforce Analytics + People Intelligence Platform**  
Built a People 360 analytics project combining employee, recruitment, performance, payroll and training datasets. Created workforce KPIs, attrition prediction outputs, diversity analysis, hiring funnel analytics, internal mobility reporting and dashboard-ready people intelligence outputs.
