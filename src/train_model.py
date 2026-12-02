import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from data_preprocessing import prepare_features

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
MODEL_DIR = PROJECT_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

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

# Chronological split: 80% earlier records, 20% later records
split_index = int(len(model_df) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]


# Define feature groups
text_feature = "cleaned_text"

categorical_features = [
    "channel",
    "product_family",
    "warranty_status",
    "source"
]

numeric_features = [
    "hour",
    "day_of_week",
    "month"
]

# Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        (
            "text",
            TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=30000,
                sublinear_tf=True
            ),
            text_feature
        ),
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numeric",
            StandardScaler(),
            numeric_features
        )
    ]
)

# Create Logistic Regression model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    ]
)

# Train model
print("\nTraining Logistic Regression model...")
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n--- MODEL EVALUATION ---")
print("Training records:", len(X_train))
print("Validation records:", len(X_test))
print("Accuracy:", round(accuracy, 4))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save model
model_path = MODEL_DIR / "best_model.pkl"
joblib.dump(model, model_path)

print("\nModel saved at:", model_path)
