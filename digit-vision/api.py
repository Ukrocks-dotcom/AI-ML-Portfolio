"""FastAPI demo: validated pixel input, model initialized once at process startup."""
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from main import dataset, train, predict_digit


@asynccontextmanager
async def lifespan(app: FastAPI):
    x_train, _, y_train, _ = dataset()
    app.state.model = train(x_train, y_train)
    yield


app = FastAPI(title="Digit Vision", version="1.0.0", lifespan=lifespan)


class PredictionRequest(BaseModel):
    pixels: list[float] = Field(min_length=64, max_length=64)


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.get("/health")
def health():
    return {"status": "ready"}


@app.post("/predict")
def predict(payload: PredictionRequest):
    try:
        digit = predict_digit(app.state.model, payload.pixels)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return {"digit": digit, "note": "8x8 dataset classifier; hand-drawn inputs may differ."}
