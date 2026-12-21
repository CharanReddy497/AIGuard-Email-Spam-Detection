
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
import joblib
import re

# Database functions
from src.database import init_db, save_prediction, get_history


# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "spam_model.pkl"
STATIC_DIR = BASE_DIR / "static"


# Initialize FastAPI
app = FastAPI(
    title="AI Email Spam Detection",
    description="Machine Learning Based Email Spam Detection System",
    version="1.0.0"
)


# Serve frontend files
app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


# Load trained model
model = joblib.load(MODEL_PATH)

# Initialize SQLite database
init_db()


# Request structure
class EmailRequest(BaseModel):
    email: str


# Clean email text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# Home route
@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


# History Dashboard Page
@app.get("/history-page")
def history_page():
    return FileResponse(STATIC_DIR / "history.html")


# Prediction History API
@app.get("/history")
def prediction_history():
    try:
        records = get_history()

        return {
            "total_records": len(records),
            "history": records
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve prediction history."
        )


# Prediction route
@app.post("/predict")
def predict_email(request: EmailRequest):

    if not request.email.strip():
        raise HTTPException(
            status_code=400,
            detail="Email message cannot be empty."
        )

    cleaned_email = clean_text(request.email)

    # ML model prediction
    prediction = model.predict([cleaned_email])[0]
    probabilities = model.predict_proba([cleaned_email])[0]

    ham_probability = float(probabilities[0]) * 100
    spam_probability = float(probabilities[1]) * 100

    # Determine category
    if prediction == 1:
        category = "SPAM"
        confidence = spam_probability
    else:
        category = "HAM (LEGITIMATE)"
        confidence = ham_probability

    # Save prediction in SQLite database
    save_prediction(
        request.email,
        category,
        round(confidence, 2),
        round(spam_probability, 2),
        round(ham_probability, 2)
    )

    # Return prediction result
    return {
        "email": request.email,
        "prediction": category,
        "confidence": round(confidence, 2),
        "spam_probability": round(spam_probability, 2),
        "ham_probability": round(ham_probability, 2)
    }
