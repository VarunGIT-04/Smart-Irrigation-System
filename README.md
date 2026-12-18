# Hybrid Neuro-Fuzzy Intelligent Crop Irrigation

Academic local simulation for Tomato, Rice, Wheat and Maize across four growth stages. A TensorFlow ANN estimates daily ETc; a scikit-fuzzy Mamdani system maps ETc, moisture and rainfall to urgency. SQLite stores simulations.

## Important scope

This is decision-support software, not sensor-connected equipment or a field-calibrated controller. Synthetic targets use ETc = Kc × ETo, so model metrics measure recovery of a generated relationship, not field accuracy. Coefficients are initial assumptions requiring local validation. Rice soil moisture is a simplified status proxy. Water comparisons are simulated.

## Setup (PowerShell, Python 3.11 recommended)

```powershell
cd D:\Smart-Irrigation-System
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ml.data_preprocessing
python -m ml.train_ann
python app.py
```

Open http://127.0.0.1:5000. Python 3.14 is supported by the pinned TensorFlow 2.22 release. If a wheel is unavailable for your platform, install Python 3.11 or 3.12 and recreate the environment.

## Tests

`pytest -q`

## Flow

Select crop/stage and enter ETo, soil moisture, temperature, humidity, rainfall and area. The ANN uses ETo/crop/stage. Fuzzy inference uses ETc/moisture/rain. Effective rainfall defaults to 0.8; net demand is max(ETc − effective rainfall, 0). Net irrigation is demand × urgency. One mm over one square metre equals one litre. Baseline uses configurable stage depths in `config.py`; water savings may be negative.

## Retrain and evaluate

`python -m ml.data_preprocessing` then `python -m ml.train_ann`. Actual MAE, RMSE and R² are written to `models/evaluation.json`. The encoder, model and metadata are stored in `models/`.

## Structure

`app.py`, `ml/`, `fuzzy/`, `services/`, `database/`, `routes/`, `templates/`, `static/`, `data/`, `models/`, `tests/`, `docs/`.

## Team contribution

Member 1: dataset, ANN, evaluation. Member 2: fuzzy system, Flask UI, database and integration. Update this section with actual contributions.

## Future work

Validate crop coefficients and fuzzy rules with local agronomists and field measurements; add seasonal calibration, uncertainty estimates and privacy-reviewed sensor integration.


## Project report

`Hybrid_Irrigation_Project_Report.docx` is an editable report draft. Replace the bracketed college, university, student, guide and academic-year details. Use the declaration and certificate formats required by your institution, and verify the team-contribution section before submission.

## GitHub: upload this local project

See `docs/github_guide.md` for the difference between cloning and publishing a project that currently exists only on this computer.
