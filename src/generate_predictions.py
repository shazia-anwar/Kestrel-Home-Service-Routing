import pandas as pd
import joblib

from pathlib import Path

from data_preprocessing import prepare_features

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
MODEL_DIR = PROJECT_DIR / "models"

# Load test data and sample submission
test_df = pd.read_csv(DATA_DIR / "test_unlabelled.csv")
sample_df = pd.read_csv(DATA_DIR / "sample_submission.csv")

# Load trained model
model = joblib.load(MODEL_DIR / "best_model.pkl")

# Prepare test features
X_test = prepare_features(test_df)

# Generate predictions
predicted_teams = model.predict(X_test)

# Create submission using sample format
predictions_df = sample_df.copy()
predictions_df["team"] = predicted_teams

# Validate submission
assert list(predictions_df.columns) == ["request_id", "team"]
assert len(predictions_df) == len(test_df)
assert predictions_df["request_id"].equals(test_df["request_id"])
assert predictions_df["team"].notna().all()
assert predictions_df["team"].isin(model.classes_).all()

# Save predictions in project root
output_path = PROJECT_DIR / "predictions.csv"

predictions_df.to_csv(output_path, index=False)

# Display results
print("\n========== PREDICTION SUMMARY ==========")
print("Test records:", len(test_df))
print("Predictions generated:", len(predictions_df))
print("Unique predicted teams:", predictions_df["team"].nunique())

print("\nPredicted team distribution:")
print(predictions_df["team"].value_counts())

print("\nSubmission columns:", list(predictions_df.columns))
print("Saved file:", output_path)

print("\nFirst five predictions:")
print(predictions_df.head())

print("\nPredictions generated and validated successfully!")
