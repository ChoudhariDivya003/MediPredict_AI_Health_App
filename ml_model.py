# Import required libraries
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib


# -----------------------------
# Create sample healthcare data
# -----------------------------

data = {
    "glucose": [
        90, 100, 110, 150, 180, 200,
        85, 95, 170, 220
    ],

    "haemoglobin": [
        14, 13, 12, 10, 9, 8,
        15, 14, 9, 7
    ],

    "cholesterol": [
        160, 180, 190, 220, 260,
        300, 150, 170, 280, 320
    ],

    "risk": [
        "Healthy",
        "Healthy",
        "Healthy",
        "Moderate Risk",
        "High Risk",
        "High Risk",
        "Healthy",
        "Healthy",
        "High Risk",
        "High Risk"
    ]
}


# Convert into DataFrame
df = pd.DataFrame(data)


# Features
X = df[
    [
        "glucose",
        "haemoglobin",
        "cholesterol"
    ]
]


# Target
y = df["risk"]


# Create ML Model
model = DecisionTreeClassifier()


# Train model
model.fit(X, y)


# Save model
joblib.dump(
    model,
    "health_model.pkl"
)


print("Health Prediction Model Created Successfully!")