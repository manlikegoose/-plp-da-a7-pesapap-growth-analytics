# PesaPap Growth Analytics

## Project Overview

This project analyses user registration, transaction activity, customer behaviour, and an onboarding A/B experiment for PesaPap, a Kenyan digital-payments startup.

The analysis uses Python (Pandas and NumPy), SQLite/SQL, and SciPy to help the growth team understand acquisition, activation, transaction performance, customer segments, cohort retention, and whether simplified onboarding (Group B) should be rolled out.

## Repository Structure

```text
plp-da-a7-pesapap-growth-analytics/
│
├── README.md
├── generate_data.py
├── users.csv
├── transactions.csv
├── experiment.csv
├── pesapap_analysis.ipynb
│
├── sql/
│   └── queries.sql
│
├── reports/
│   └── growth_memo.md
│
├── requirements.txt
└── .gitignore
```

## Dataset Tables

| Table | Description | Primary Key |
|---|---|---|
| users | Registered users, signup dates, counties and acquisition channels | user_id |
| transactions | User transactions, dates, products and amounts | txn_id |
| experiment | A/B experiment group assignments and conversion outcomes | user_id |

The `transactions.user_id` column references `users.user_id`.

## How to Run

1. Clone or download this repository.
2. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

3. Generate the datasets if they are not already available:

   ```bash
   python generate_data.py
   ```

4. Open `pesapap_analysis.ipynb` using Jupyter Notebook or Google Colab.
5. Run all notebook cells from top to bottom.

The notebook loads the CSV datasets, creates the SQLite database, executes SQL queries, calculates KPIs, performs RFM and cohort analysis, and evaluates the A/B experiment.

## Analysis Performed

- KPI scorecard and metric dictionary
- SQL business analysis
- Customer RFM segmentation
- Cohort retention analysis
- A/B experiment evaluation
- Statistical significance testing
- Business recommendations

## Headline Recommendation

The final recommendation on simplified onboarding should be based on the observed conversion rates, relative lift, p-value and 95% confidence interval from the A/B experiment.

## Data Quality and Limitations

- The datasets are synthetic and do not represent actual PesaPap customers.
- The transaction observation period begins after some users' signup dates. Earlier signup dates are not necessarily data errors.
- RFM analysis includes only users who completed at least one transaction.
- Incomplete cohort months should not be interpreted as zero retention.
- Statistical significance alone does not guarantee business impact or successful real-world implementation.
