from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
import joblib
import pandas as pd
import shap

app = FastAPI()

# Load models and preprocessor
try:
    preprocessor = joblib.load("models/preprocessor.joblib")
    xgboost_model = joblib.load("models/xgboost_model.joblib")
    # For SHAP
    explainer = shap.TreeExplainer(xgboost_model)
except FileNotFoundError:
    raise RuntimeError("Models not found. Please run training scripts.")

# Dependency to get DB session
def get_db():
    db = models.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    models.create_tables()

@app.post("/detect", response_model=schemas.DetectionResponse)
async def detect_threat(event: schemas.EventCreate, db: Session = Depends(get_db)):
    # Convert event to DataFrame for preprocessing
    event_df = pd.DataFrame([event.dict()])
    event_processed = preprocessor.transform(event_df)
    
    # Supervised detection
    prediction = xgboost_model.predict(event_processed)[0]
    confidence = xgboost_model.predict_proba(event_processed)[0].max()
    is_threat = prediction != 'BENIGN'
    threat_type = prediction if is_threat else 'None'
    
    # Save event and alert to DB
    new_event = models.Event(**event.dict())
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    
    if is_threat:
        new_alert = models.Alert(event_id=new_event.id, detection_model="XGBoost", threat_type=threat_type, confidence=confidence)
        db.add(new_alert)
        db.commit()
        
    return {"is_threat": is_threat, "threat_type": threat_type, "confidence": confidence}

@app.post("/explain")
async def get_explanation(event: schemas.EventCreate):
    event_df = pd.DataFrame([event.dict()])
    event_processed = preprocessor.transform(event_df)
    shap_values = explainer.shap_values(event_processed)
    
    # Get feature names from preprocessor
    feature_names = preprocessor.get_feature_names_out()
    
    # Convert to a format that's easy for the frontend to consume
    explanation_data = {
        "base_value": explainer.expected_value,
        "shap_values": shap_values.tolist(),
        "feature_names": feature_names.tolist()
    }
    return explanation_data
