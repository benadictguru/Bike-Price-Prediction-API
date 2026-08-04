from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Create FastAPI app
app = FastAPI(
    title="Bike Price Prediction API",
    description="Predict the selling price of a used bike using Machine Learning",
    version="1.0"
)

# Load model
model = joblib.load("bike_price_model.pkl")

# Load encoders
name_encoder = joblib.load("name_encoder.pkl")
seller_encoder = joblib.load("seller_type_encoder.pkl")
owner_encoder = joblib.load("owner_encoder.pkl")


# Input schema
class BikeInput(BaseModel):
    name: str
    year: int
    seller_type: str
    owner: str
    km_driven: int
    ex_showroom_price: float


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "🚀 Bike Price Prediction API is Running Successfully!"
    }


# Prediction endpoint
@app.post("/predict")
def predict(data: BikeInput):

    # ---------- Step 6 starts here ----------
    encoded_name = name_encoder.transform([data.name])[0]
    encoded_seller = seller_encoder.transform([data.seller_type])[0]
    encoded_owner = owner_encoder.transform([data.owner])[0]
    # ---------- Step 6 ends here ----------

    # Create DataFrame
    input_data = pd.DataFrame([{
        "name": encoded_name,
        "year": data.year,
        "seller_type": encoded_seller,
        "owner": encoded_owner,
        "km_driven": data.km_driven,
        "ex_showroom_price": data.ex_showroom_price
    }])

    # Prediction
    prediction = model.predict(input_data)

    return {
        "Predicted Bike Price": round(float(prediction[0]), 2)
    }