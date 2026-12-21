
import joblib
from pathlib import Path

# Find saved model
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "spam_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)

print("=" * 45)
print("       EMAIL SPAM DETECTION SYSTEM")
print("=" * 45)

# Enter email
email = input("\nEnter your email message: ")

# Predict email category
prediction = model.predict([email])[0]

# Get prediction probability
probability = model.predict_proba([email])[0]
confidence = max(probability) * 100

print("\n========== PREDICTION RESULT ==========")

if prediction == 1:
    print("Email Category: SPAM")
else:
    print("Email Category: HAM (LEGITIMATE)")

print("Confidence:", round(confidence, 2), "%")
print("=======================================")
