
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException, Request

from app.schemas import (
    TicketRequest,
    PredictionResponse,
    BatchTicketRequest,
    BatchPredictionResponse,
)


MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "baseline_models.joblib"
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load both trained models once when the API starts."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    models = joblib.load(MODEL_PATH)

    app.state.category_model = models["category"]
    app.state.priority_model = models["priority"]

    print("Category and priority models loaded successfully.")

    yield

    print("FastAPI application shutting down.")


app = FastAPI(
    title="Support Ticket Classification API",
    description="Predict support ticket category and priority.",
    version="1.0.0",
    lifespan=lifespan,
)


def predict_ticket(text: str, request: Request) -> PredictionResponse:
    """Predict category, priority, and category confidence."""

    category_model = request.app.state.category_model
    priority_model = request.app.state.priority_model

    try:
        category_prediction = category_model.predict([text])[0]
        priority_prediction = priority_model.predict([text])[0]

        if hasattr(category_model, "predict_proba"):
            probabilities = category_model.predict_proba([text])[0]
            confidence = float(np.max(probabilities))
        else:
            confidence = 0.0

        return PredictionResponse(
            category=str(category_prediction).replace("_", " ").title(),
            priority=str(priority_prediction).replace("_", " ").title(),
            confidence=round(confidence, 4),
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(exc)}",
        ) from exc


@app.get("/health")
async def health(request: Request):
    """Check API and model availability."""

    models_loaded = (
        hasattr(request.app.state, "category_model")
        and hasattr(request.app.state, "priority_model")
    )

    if not models_loaded:
        raise HTTPException(status_code=503, detail="Models are not loaded")

    return {
        "status": "healthy",
        "models_loaded": True,
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict(ticket: TicketRequest, request: Request):
    """Predict one support ticket."""

    return predict_ticket(ticket.text, request)


@app.post("/predict-batch", response_model=BatchPredictionResponse)
async def predict_batch(
    batch: BatchTicketRequest,
    request: Request,
):
    """Predict multiple support tickets."""

    predictions = [
        predict_ticket(ticket.text, request)
        for ticket in batch.tickets
    ]

    return BatchPredictionResponse(
        predictions=predictions,
        total=len(predictions),
    )
