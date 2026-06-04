# FYP Book-2 Ch03: Predicting Student Performance

## Student attribution

| Role | Name | Roll No | Project title |
|---|---|---|---|
| **Primary** | MUHAMMAD ZAHID | `F22BINFT1M01037` | Predicting Academic Success Using Machine Learning Algorithms in Higher Education |
| Secondary | — | — | — |

Section: Spring 2026 BSIT (7th semester) FYP cohort.


Translated from chapter 03 of *Advanced Learning Analytics Methods: AI,
Precision and Complexity* (Springer 2025; CC BY-NC-SA 4.0).
Source R/Quarto: `../book2/ch03-prediction/ch03-prediction.qmd`.

## Run

From PowerShell:

```powershell
.\run\run_project.ps1
```

This (a) runs the offline pipeline if `outputs/backend/dashboard.json` is missing,
(b) starts the FastAPI backend on **:9603**, and (c) serves the frontend on
**:8603**.

## Endpoints

- `GET  http://127.0.0.1:9603/health`
- `GET  http://127.0.0.1:9603/schema`
- `POST http://127.0.0.1:9603/predict`

## Status

Scaffolded; pipeline + live prediction implementation pending. See top-level
`FYP_BOOK2_PORTFOLIO.md` for the wave schedule.
