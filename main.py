"""MindBloom | Student wellness check-in by Rishi Yadav.

Keep index.html and your trusted joblib pipeline beside this file.
Run with: python main.py
For hosting: python -m uvicorn main:app --host 0.0.0.0 --port $PORT
Install: python -m pip install fastapi uvicorn pandas joblib scikit-learn==1.10.0
"""

import logging
import math
import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

BASE_DIR = Path(__file__).resolve().parent
logger = logging.getLogger("uvicorn.error")
app = FastAPI(title="MindBloom | Rishi Yadav", version="1.0")

# These are the exact country groups in Health_scr.ipynb.
COUNTRIES = {name.casefold(): name for name in (
    "India", "USA", "Canada", "Australia", "UK", "Germany",
    "Mexico", "Turkey", "France", "Other",
)}
COUNTRIES.update({"united states": "USA", "united states of america": "USA",
                  "united kingdom": "UK", "us": "USA"})


class StudentData(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, allow_inf_nan=False)

    age: int = Field(ge=10, le=100)
    gender: Literal["Male", "Female"]
    country: str = Field(min_length=1, max_length=120)
    academic_level: Literal["Undergraduate", "Graduate", "High School"]
    most_used_platform: Literal[
        "Facebook", "LinkedIn", "Instagram", "Snapchat", "Twitter", "YouTube",
        "TikTok", "LINE", "KakaoTalk", "VKontakte", "WhatsApp", "WeChat",
    ]
    purpose_of_use: Literal["Networking", "Education", "Entertainment", "News"]
    avg_daily_usage_hours: float = Field(ge=0, le=24)
    daily_unlocks: int = Field(ge=0)
    study_hours: float = Field(ge=0, le=24)
    physical_activity_hours: float = Field(ge=0, le=24)
    sleep_hours_per_night: float = Field(ge=0, le=24)
    stress_level: Literal["Low", "Medium", "High", "Very High"]


class PredictionResponse(BaseModel):
    predicted_mental_health_score: float


@lru_cache(maxsize=1)
def load_pipeline():
    """Load the saved preprocessing + Random Forest pipeline once per worker."""
    # The original notebook uses "Heaalth". Prefer the corrected name if both exist.
    for name in ("Mental_Health_Model.pkl", "Mental_Heaalth_Model.pkl"):
        path = BASE_DIR / name
        if path.is_file():
            return joblib.load(path)
    raise FileNotFoundError(f"Place Mental_Health_Model.pkl beside {__file__}")


def model_input(data: StudentData) -> pd.DataFrame:
    """Use the same column names and order as X in the training notebook."""
    return pd.DataFrame([{
        "Study_Hours": data.study_hours,
        "Age": data.age,
        "Avg_Daily_Usage_Hours": data.avg_daily_usage_hours,
        "Daily_Unlocks": data.daily_unlocks,
        "Physical_Activity_Hours": data.physical_activity_hours,
        "Sleep_Hours_Per_Night": data.sleep_hours_per_night,
        "Stress_Level": data.stress_level,
        "Gender": data.gender,
        "Academic_Level": data.academic_level,
        "Most_Used_Platform": data.most_used_platform,
        "Purpose_Of_Use": data.purpose_of_use,
        "Country_Grouped": COUNTRIES.get(data.country.casefold(), "Other"),
    }])


@app.get("/", include_in_schema=False)
def home():
    # Serve only the UI, never the model or training data.
    return FileResponse(BASE_DIR / "index.html", media_type="text/html",
                        headers={"Cache-Control": "no-cache"})


@app.post("/predict", response_model=PredictionResponse)
def predict(data: StudentData, response: Response):
    response.headers["Cache-Control"] = "no-store"
    try:
        pipeline = load_pipeline()
    except FileNotFoundError:
        logger.error("Missing model. Put Mental_Health_Model.pkl in %s", BASE_DIR)
        raise HTTPException(503, "The model file is missing from the server.") from None
    except Exception:
        logger.exception("Check your model file and training package versions.")
        raise HTTPException(503, "The server could not load the model.") from None

    try:
        score = float(pipeline.predict(model_input(data))[0])
        if not math.isfinite(score) or not 0 <= score <= 10:
            raise ValueError("Model output is outside the score scale.")
    except Exception:
        logger.exception("Prediction failed. Check the saved pipeline and its columns.")
        raise HTTPException(500, "The model could not calculate a score.") from None
    return PredictionResponse(predicted_mental_health_score=round(score, 2))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=os.getenv("HOST", "127.0.0.1"),
                port=int(os.getenv("PORT", "8000")))
