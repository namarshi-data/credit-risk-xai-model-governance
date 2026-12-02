# Reproducibility Runbook

## Purpose

This runbook explains how to reproduce the project locally, from the raw workbook to the final governance outputs.

---

## Recommended Environment

- Python: 3.10.x
- OS tested by project owner: Windows / PowerShell
- Package management: `venv` + `pip`

The project pins Python dependencies in `requirements.txt`.

---

## 1. Clone the Repository

```bash
git clone https://github.com/namarshi-data/credit-risk-xai-model-governance.git
cd credit-risk-xai-model-governance
```

---

## 2. Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 3. Add Raw Data Locally

Place the raw workbook here:

```text
data/raw/Credit_Risk_Dataset.xlsx
```

Raw data is intentionally excluded from GitHub.

---

## 4. Run Pipelines in Order

```powershell
python scripts/run_data_pipeline.py
python scripts/run_cleaning_pipeline.py
python scripts/run_portfolio_monitoring_pipeline.py
python scripts/run_feature_engineering_pipeline.py
python scripts/run_model_training_pipeline.py
python scripts/run_threshold_selection_pipeline.py
python scripts/run_explainability_pipeline.py
python scripts/run_governance_pipeline.py
```

---

## 5. Expected Final Results

Notebook 07 / threshold pipeline should show:

```text
Recommended operational model: xgboost_weighted_baseline
Operating threshold: 0.560
Test recall: 62.21%
Test precision: 19.09%
Test review rate: 29.46%
```

Notebook 08 / explainability pipeline should show the same champion model and threshold.

---

## 6. Expected Output Folders

```text
reports/tables/
reports/figures/
reports/governance/
reports/html/
reports/model_artifacts/
```

Important: `reports/model_artifacts/` should stay local and should not be committed.

---

## 7. Final Governance Outputs

Expected final governance markdown files:

```text
reports/governance/09_model_card.md
reports/governance/09_model_validation_summary.md
reports/governance/09_model_monitoring_plan.md
reports/governance/09_stakeholder_brief.md
```

Numbered files (`05_`, `06_` and so on) are the current outputs of each notebook or pipeline step.

---

## 8. Troubleshooting

### Import errors from saved `.joblib` models

Saved models must be loaded with the same package versions used to train them. Reinstall from `requirements.txt`, or rerun Notebook 06 to retrain.

### Deepchecks or joblib warnings

Warnings related to `joblib_memmapping_folder` or `resource_tracker` are usually cleanup warnings after successful execution. They do not necessarily indicate pipeline failure.

### SHAP shows `feature_0`, `feature_1`, etc.

The explainability step maps transformed columns back to feature names using the fitted preprocessor. If generic names appear, rerun Notebook 06 so the saved model and its feature metadata match, then rerun Notebook 08.

### Notebook 08 shows a stale threshold

Notebook 08 reads `07_operational_threshold_recommendation_validation.csv` first. Rerun Notebook 07 (or `run_threshold_selection_pipeline.py`) before Notebook 08.

---

## 9. GitHub Safety Check

Before committing:

```bash
git status
```

Do not commit:

```text
data/raw/
data/interim/
data/processed/
reports/model_artifacts/
*.joblib
*.pkl
.env
.venv/
```

Row-level prediction, SHAP, and counterfactual outputs should also be reviewed before committing.

---

## 10. Validation Commands

The same checks run in GitHub Actions on every push:

```bash
python -m compileall -q src scripts tests
pytest tests -q
```
