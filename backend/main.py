
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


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


# Home route
@app.get("/")
def home():
    return {
        "message": "California House Price Prediction API is running!"
    }


# Receive California Housing details
@app.post("/property-details")
def receive_property(property: PropertyDetails):
    return {
        "message": "California housing details received successfully",
        "property_details": property.model_dump()
    }
