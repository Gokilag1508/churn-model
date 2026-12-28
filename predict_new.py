import joblib
import pandas as pd

# Load trained model
model = joblib.load("best_model.pkl")

# Read new data
new_data = pd.read_csv("new_customers.csv")

# Predict probabilities
probabilities = model.predict_proba(new_data)[:, 1]

# Save predictions
predictions = pd.DataFrame({
    "Probability": probabilities
})

predictions.to_csv("predictions.csv", index=False)

print("Predictions saved successfully!")