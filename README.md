# Retail Credit Risk Analytics: Explainable Default Prediction

A Python credit-risk project combining data-quality checks, default-risk modelling, SHAP explanations and threshold selection under a review-capacity constraint. On held-out test data, the selected XGBoost model identified 62.2% of observed defaults while flagging 29.5% of records for review.

**134,417 portfolio records · XGBoost · SHAP · Model governance documentation**

> Independent portfolio demonstration for manual-review prioritization and portfolio monitoring. Results are retrospective model evaluations, not measured reductions in defaults or credit losses.

---

## At a glance

| Area | Project summary |
|---|---|
| **Business problem** | A credit-review team has limited capacity and needs to prioritize borrowers with elevated default risk. |
| **What I built** | A workflow covering Excel ingestion, data-quality assessment, portfolio analysis, feature engineering, model comparison, threshold selection, explainability and governance documentation. |
| **Selected model** | Class-weighted XGBoost baseline, with a threshold selected on validation data under a 30% review-rate constraint. |
| **Test result** | 62.21% recall and 19.09% precision while flagging 29.46% of records for review. |
| **Intended use** | Risk ranking, manual-review prioritization and portfolio monitoring—not automated credit approval or decline. |
| **Core tools** | Python, pandas, NumPy, scikit-learn, XGBoost and SHAP. |

---

## Business problem

A useful credit-risk model must do more than assign a score. It must help analysts decide which records warrant attention, explain the factors influencing those scores and make the workload trade-off visible.

This project addresses five questions:

- Which borrower and loan segments show elevated observed default rates?
- Which data-quality issues could affect analysis and model reliability?
- Which features are appropriate at the intended prediction point?
- How much default capture is possible within a limited review capacity?
- What explanations, documentation and monitoring would support further evaluation?

---

## Model results and review trade-off

The operating threshold was selected using validation data, then evaluated on the held-out test set.

| Measure | Held-out test result |
|---|---:|
| ROC-AUC | 0.7478 |
| PR-AUC | 0.2147 |
| Selected threshold | 0.560 |
| Recall | 62.21% |
| Precision | 19.09% |
| Review rate | 29.46% |

**What this means:** The selected threshold identified approximately 62 of every 100 observed defaults while flagging approximately 29 of every 100 records for review. About one in five flagged records corresponded to an observed default.

This illustrates the trade-off between default capture and review workload. It does not establish that reviewing those records would prevent default or reduce losses.

The review rate remained below the project’s 30% capacity assumption on the test set. A fixed threshold would not guarantee the same review volume on future data.

Accuracy is not the primary evaluation measure because the dataset is imbalanced, with an observed default rate of approximately 9.04%.

---

## Analytical findings and decisions

| Finding or consideration | Project response |
|---|---|
| Default rates vary across borrower and loan segments. | Analyze segment-level outcomes alongside overall model performance. |
| Missing values may contain predictive information. | Retain missingness indicators and document their potential dependence on data-capture processes. |
| Repayment-derived fields can introduce leakage. | Exclude identified target-adjacent variables from predictive features and retain appropriate fields for descriptive monitoring. |
| The classification threshold determines review workload. | Select the threshold on validation data under an explicit review-rate constraint. |
| Model scores require interpretation. | Use SHAP for global and individual explanations, supported by documented limitations. |
| Predictive performance alone is insufficient for deployment. | Produce a model card, validation summary, monitoring plan and control documentation. |

---

## Data and preparation

The project begins with a multi-sheet Excel workbook containing loan, employment, personal and credit-behaviour information.

| Area | Scope |
|---|---|
| Portfolio size | 134,417 records |
| Observed default rate | Approximately 9.04% |
| Source format | Excel workbook |
| Preparation | Schema review, missing-value assessment, duplicate review, cleaning and feature engineering |
| Data availability | Raw workbook excluded from the repository |

The preparation workflow examines record structure and data quality before modelling. Missingness indicators and other derived features are documented so their role can be reviewed alongside model results.

The dataset is used for portfolio demonstration and should not be represented as a production Canadian bank portfolio.

---

## Modelling approach

1. **Define the analytical objective:** Rank default risk for manual-review prioritization.
2. **Inspect and prepare the data:** Review schemas, missing values, duplicates and reporting consistency.
3. **Explore portfolio risk:** Examine target balance and borrower/loan segments.
4. **Review feature eligibility:** Exclude identified leakage-prone and sensitive fields.
5. **Train and compare models:** Evaluate logistic regression, random forest and XGBoost approaches.
6. **Select an operating threshold:** Use validation data to assess default capture, precision, review volume and illustrative cost trade-offs.
7. **Evaluate on held-out data:** Report the selected model’s test performance.
8. **Explain and document:** Produce SHAP outputs, diagnostic explanations and governance documentation.

Model selection, threshold selection and deployment approval are separate decisions. This project demonstrates the first two and provides documentation to support further review; it does not establish production approval.

---

## Explainability

The project includes:

- Global SHAP analysis to summarize features influencing model scores.
- Individual explanations to inspect why a record receives a higher or lower score.
- Anchor-style rules and counterfactual diagnostics to explore model behaviour.

Explanations describe the model’s behaviour, not causal relationships. Counterfactual scenarios are diagnostic exercises rather than customer recommendations or automatic adverse-action reasons.

---

## Governance and monitoring

| Area | Project treatment |
|---|---|
| Feature leakage | Review and exclusion of identified repayment-derived and target-adjacent predictors |
| Evaluation separation | Separate training, validation and test stages |
| Threshold selection | Validation-based selection under an explicit review-capacity assumption |
| Performance reporting | ROC-AUC, PR-AUC, recall, precision and review rate |
| Explainability | Global and individual SHAP analysis with interpretation boundaries |
| Documentation | Model card, validation summary, monitoring plan, control register, risk-limit register and stakeholder brief |
| Intended-use restriction | Manual-review prioritization and portfolio monitoring |

The monitoring plan describes proposed checks for performance, score distributions, review volume and data quality. These are project controls, not evidence of a deployed monitoring system.

Before operational use, further work would include independent validation, calibration assessment, fairness testing, temporal evaluation and appropriate privacy, legal and model-risk review.

---

## Technical skills demonstrated

| Area | Tools and methods |
|---|---|
| Data preparation | pandas, NumPy, openpyxl, Excel ingestion and schema review |
| Portfolio analysis | Exploratory analysis, segment comparisons and risk reporting |
| Machine learning | scikit-learn, XGBoost, random forest, logistic regression and class-imbalance handling |
| Evaluation | ROC-AUC, PR-AUC, recall, precision and review-capacity trade-offs |
| Explainability | SHAP, anchor-style rules and counterfactual diagnostics |
| Visualization | matplotlib, seaborn and Plotly |
| Governance communication | Model documentation, monitoring proposals, control registers and stakeholder summaries |

---

## Where to start reviewing

| Documentation | What to review |
|---|---|
| [Model results summary](docs/model_results_summary.md) | Model comparison and operating results |
| [Governance and controls](docs/governance_and_controls.md) | Intended use, limitations and control design |
| [Explainability outputs](docs/explainability_outputs.md) | Model drivers and individual explanations |
| [Notebook workflow](docs/notebook_workflow.md) | Analytical sequence and implementation details |

Additional visual outputs include the [target distribution](reports/figures/04_target_distribution.png) and [global SHAP drivers](reports/figures/08_xai_global_grouped_shap_top_features.png).

---

## Run locally

**Requirements:** Python 3.10 and access to the source workbook.

From the repository root, create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Place the required workbook at:

```text
data/raw/Credit_Risk_Dataset.xlsx
```

Follow the [notebook workflow](docs/notebook_workflow.md) and run notebooks 00 through 09 in order.

**Reproducibility limitation:** The raw workbook is not included. A repository download alone is therefore insufficient to reproduce the complete analysis. Published outputs and documentation can be reviewed without it.

---

## Scope and limitations

- Results describe the supplied dataset and do not demonstrate performance on a production Canadian lending portfolio.
- Held-out test performance does not establish stability across future periods, institutions or changing borrower populations.
- The selected threshold satisfies the review-capacity assumption on the evaluated sample; future review rates may differ.
- Model scores should not be interpreted as calibrated probabilities of default without calibration assessment.
- Missingness indicators may reflect data-collection practices that change over time.
- Illustrative cost assumptions support scenario comparison, not claims of realized savings.
- SHAP and diagnostic explanations do not establish causation or replace independent validation.
- The model supports investigation and prioritization; it is not an automated lending decision system.

---

## About the author

**Namarshi Palit**
Data Analyst focused on banking analytics, credit risk, data quality and reporting.

[GitHub](https://github.com/namarshi-data) · [LinkedIn](https://www.linkedin.com/in/namarshi-palit-1a9534186) · [Email](mailto:namarshi.palit.official@gmail.com)
