# 🚀 Bike Price Prediction REST API using Machine Learning, FastAPI & Docker

## 📌 Project Overview

This project demonstrates an end-to-end Machine Learning workflow by building and deploying a Bike Price Prediction model as a REST API using FastAPI and Docker.

The model predicts the selling price of a used bike based on multiple features such as bike model, manufacturing year, seller type, ownership history, kilometers driven, and ex-showroom price.

---

## 🎯 Project Objectives

- Perform data preprocessing and feature engineering
- Train a Machine Learning regression model
- Evaluate model performance using regression metrics
- Save the trained model and encoders
- Build REST API endpoints using FastAPI
- Containerize the application using Docker
- Demonstrate real-time predictions through API endpoints

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Uvicorn
- Joblib
- Docker

---

## 📂 Project Structure

```
Bike-Price-Prediction-API/

│── app.py
│── bike_data.csv
│── train_model.ipynb
│── bike_price_model.pkl
│── name_encoder.pkl
│── seller_type_encoder.pkl
│── owner_encoder.pkl
│── requirements.txt
│── Dockerfile
│── README.md
```

---

## 📊 Machine Learning Workflow

- Data Collection
- Data Cleaning
- Label Encoding
- Feature Selection
- Train-Test Split
- Random Forest Regression
- Model Evaluation
- Model Serialization using Joblib

---

## 📈 Model Evaluation

Metrics Used:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

Visualization:

- Actual vs Predicted Prices
- Feature Importance Graph

---

## 🌐 REST API Endpoints

### Home Endpoint

```
GET /
```

Response

```json
{
  "message": "🚀 Bike Price Prediction API is Running Successfully!"
}
```

---

### Prediction Endpoint

```
POST /predict
```

Example Request

```json
{
  "name": "Royal Enfield Classic 350",
  "year": 2021,
  "seller_type": "Individual",
  "owner": "1st owner",
  "km_driven": 15000,
  "ex_showroom_price": 120000
}
```

Example Response

```json
{
  "Predicted Bike Price": 94563.42
}
```

---

## 🐳 Docker

Build Docker Image

```bash
docker build -t bike-price-api .
```

Run Container

```bash
docker run -p 8000:8000 bike-price-api
```

API Documentation

```
http://localhost:8000/docs
```

---

## ▶ Running the Project

Install Dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
python -m uvicorn app:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## 📌 Future Improvements

- Deploy API on Render/Railway
- Database Integration
- User Authentication
- Improved Error Handling
- Model Versioning
- Cloud Deployment

---

## 👨‍💻 Developed By

Guru Benadict

Machine Learning Virtual Internship Project