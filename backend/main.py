
import pickle
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent

with open(BASE_DIR / 'models' / 'model.pkl', 'rb') as file:
    model = pickle.load(file)

with open(BASE_DIR / 'models' / 'encoder.pkl', 'rb') as file:
    encoder = pickle.load(file)

app = FastAPI(
    title="California House Price Prediction API",
    description="API for predicting median house values using California Housing dataset features.",
    version="1.0.0",
)


# Allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# California Housing input features
class PropertyDetails(BaseModel):
    longitude: float
    latitude: float
    median_house_age: float
    total_rooms: float
    total_bedrooms: float
    population: float
    households: float
    median_income: float
    ocean_proximity: Literal[
        "<1H OCEAN",
        "INLAND",
        "ISLAND",
        "NEAR BAY",
        "NEAR OCEAN"
    ]



# Receive California Housing details
@app.post("/property-details")
def receive_property(property: PropertyDetails):

    sample = pd.DataFrame([property.model_dump()])

    sample_encoded = encoder.transform(sample[['ocean_proximity']])

    sample_final = np.concatenate((sample_encoded.toarray(),
        sample[['longitude', 'latitude', 'median_house_age',
                'total_rooms', 'total_bedrooms', 'population',
                'households', 'median_income']].values), axis=1)

    predicted_price = model.predict(sample_final)

    return {
        "predicted_price": round(float(predicted_price[0]), 2)
    }

# Serve frontend
app.mount("/", StaticFiles(directory=BASE_DIR / "frontend", html=True), name="frontend")
