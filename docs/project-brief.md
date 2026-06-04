# Project Brief — Book 2 Ch03 Predicting Student Performance

## Student attribution

| Role | Name | Roll No | Project title |
|---|---|---|---|
| **Primary** | MUHAMMAD ZAHID | `F22BINFT1M01037` | Predicting Academic Success Using Machine Learning Algorithms in Higher Education |
| Secondary | — | — | — |

Section: Fall 2025 BSIT (7th semester) FYP cohort.


## Source
- *Advanced Learning Analytics Methods: AI, Precision and Complexity* (Saqr, López-Pernas et al., Springer 2025)
- Chapter `book2/ch03-prediction/` (CC BY-NC-SA 4.0)

## FYP framing
Translate the chapter's R/Quarto analysis into a Python pipeline + a FastAPI
live-prediction service. The student uses the dashboard's form to submit
inputs and receives the model's prediction via HTTP.

## Methodology
TODO: capture the chapter's modelling choices, data preparation, and outputs.

## Deliverables
- `backend/run_prediction_pipeline.py` — reproduces the chapter's analysis in Python.
- `backend/api.py` — FastAPI endpoint `/predict`.
- `frontend/` — manual-input dashboard that POSTs to the API.
- `outputs/backend/dashboard.json` — artifact consumed by the frontend.
