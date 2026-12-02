import pandas as pd
import joblib

from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from data_preprocessing import prepare_features

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
MODEL_DIR = PROJECT_DIR / "models"
EVIDENCE_DIR = PROJECT_DIR / "evidence"

EVIDENCE_DIR.mkdir(exist_ok=True)

# Load datasets
train_df = pd.read_csv(DATA_DIR / "train.csv")
resolution_df = pd.read_csv(DATA_DIR / "resolution_log.csv")

# Normalize team names
team_mapping = {
    "Installations": "Installs & Demo",
    "Consumables": "Filters & Consumables"
}

resolution_df["final_team_clean"] = (
    resolution_df["final_team"].replace(team_mapping)
)

# Merge training and resolution data
model_df = train_df.merge(
    resolution_df[["request_id", "final_team_clean"]],
    on="request_id",
    how="inner"
)

# Prepare features and target
X = prepare_features(model_df)
y = model_df["final_team_clean"]

# Chronological validation split
split_index = int(len(model_df) * 0.8)

X_test = X.iloc[split_index:]
y_test = y.iloc[split_index:]

# Load trained model
model = joblib.load(MODEL_DIR / "best_model.pkl")

# Generate predictions
y_pred = model.predict(X_test)

# Calculate evaluation metrics
accuracy = accuracy_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")
print("Validation records:", len(y_test))
print("Accuracy:", round(accuracy, 4))
print("Error rate:", round(1 - accuracy, 4))

print("\n========== CLASSIFICATION REPORT ==========")

report = classification_report(
    y_test,
    y_pred,
    output_dict=True,
    zero_division=0
)

print(classification_report(y_test, y_pred, zero_division=0))

# Save classification report
report_df = pd.DataFrame(report).transpose()
report_df.to_csv(
    EVIDENCE_DIR / "evaluation_report.csv"
)

# Confusion matrix
labels = sorted(y_test.unique())

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

cm_df = pd.DataFrame(
    cm,
    index=labels,
    columns=labels
)

cm_df.to_csv(
    EVIDENCE_DIR / "confusion_matrix.csv"
)

# Detailed error analysis
error_df = pd.DataFrame({
    "actual_team": y_test.values,
    "predicted_team": y_pred
})

error_df["correct"] = (
    error_df["actual_team"] == error_df["predicted_team"]
)

error_df["error_type"] = error_df.apply(
    lambda row: "Correct" if row["correct"]
    else f'{row["actual_team"]} -> {row["predicted_team"]}',
    axis=1
)

error_df.to_csv(
    EVIDENCE_DIR / "error_analysis.csv",
    index=False
)

# Error summary
wrong_predictions = error_df[~error_df["correct"]]

print("\n========== ERROR ANALYSIS ==========")
print("Correct predictions:", int(error_df["correct"].sum()))
print("Wrong predictions:", len(wrong_predictions))

print("\nMost common routing errors:")
print(
    wrong_predictions["error_type"]
    .value_counts()
    .head(10)
)

# Estimated business impact
misroute_cost = 565

estimated_cost = len(wrong_predictions) * misroute_cost

print("\n========== ESTIMATED BUSINESS IMPACT ==========")
print("Assumed cost per misroute: Rs.", misroute_cost)
print("Validation misroutes:", len(wrong_predictions))
print("Estimated validation misroute cost: Rs.", estimated_cost)

print("\nEvaluation files saved in:", EVIDENCE_DIR)
print("\nEvaluation completed successfully.")
