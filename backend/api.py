"""FastAPI server for book-2 ch03 (Predicting Student Performance).

Loads the RandomForestRegressor pipeline saved by `run_prediction_pipeline.py`,
exposes /health, /schema, /predict.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import joblib
import numpy as np

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_SHARED = _PROJECT_ROOT / "fyp-shared" / "python"  # <-- Removed .parent here
if str(_SHARED) not in sys.path:
    sys.path.insert(0, str(_SHARED))

from fyp_shared.api import create_app  # noqa: E402

_DASHBOARD_PATH = _PROJECT_ROOT / "outputs" / "backend" / "dashboard.json"
_MODEL_PATH = _PROJECT_ROOT / "outputs" / "backend" / "models" / "rf_pipeline.joblib"


def _load():
    if not _DASHBOARD_PATH.exists():
        raise RuntimeError(f"{_DASHBOARD_PATH} missing; run run/run_pipeline.ps1 first.")
    data = json.loads(_DASHBOARD_PATH.read_text(encoding="utf-8"))
    manual = data["manual_demo"]
    return {
        "feature_order": list(manual["feature_order"]),
        "field_schema": list(manual["field_schema"]),
        "cohort": dict(manual["cohort"]),
        "model": joblib.load(_MODEL_PATH),
    }


_ART = _load()
_FEATURES: List[str] = _ART["feature_order"]
_COHORT: Dict[str, float] = _ART["cohort"]
_MODEL = _ART["model"]

_SCHEMA = {
    "input_type": "tabular",
    "feature_order": _FEATURES,
    "field_schema": _ART["field_schema"],
    "cohort": _COHORT,
}


def predict(payload: Dict[str, Any]) -> Dict[str, Any]:
    values = payload.get("values", payload)
    if not isinstance(values, dict):
        raise ValueError("payload.values must be an object {feature_name: number}")
    row: List[float] = []
    for f in _FEATURES:
        if f not in values:
            raise ValueError(f"missing feature: {f}")
        try:
            row.append(float(values[f]))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"feature {f!r} is not numeric") from exc

    predicted = float(_MODEL.predict(np.array([row], dtype=float))[0])
    mean_grade = float(_COHORT.get("mean_grade", predicted))
    median_grade = float(_COHORT.get("median_grade", mean_grade))
    delta = predicted - mean_grade
    band = "above_average" if delta >= 1.5 else ("below_average" if delta <= -1.5 else "near_average")
    return {
        "prediction": {
            "predicted_grade": round(predicted, 2),
            "band": band,
            "delta_vs_mean": round(delta, 2),
            "vs_median": round(predicted - median_grade, 2),
        },
        "cohort": _COHORT,
        "echo": {"values": dict(zip(_FEATURES, row))},
    }


app = create_app(
    title="Book-2 Ch03 Predicting Student Performance",
    predict_fn=predict,
    schema_dict=_SCHEMA,
)
