import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

# Load datasets
train_df = pd.read_csv(DATA_DIR / "train.csv")
test_df = pd.read_csv(DATA_DIR / "test_unlabelled.csv")
resolution_df = pd.read_csv(DATA_DIR / "resolution_log.csv")
teams_df = pd.read_csv(DATA_DIR / "teams.csv")
submission_df = pd.read_csv(DATA_DIR / "sample_submission.csv")

# Display dataset shapes
print("\n--- DATASET SHAPES ---")
print("Train:", train_df.shape)
print("Test:", test_df.shape)
print("Resolution:", resolution_df.shape)
print("Teams:", teams_df.shape)
print("Sample Submission:", submission_df.shape)

# Display first five rows
print("\n--- TRAIN DATA ---")
print(train_df.head())

print("\n--- RESOLUTION DATA ---")
print(resolution_df.head())

print("\n--- TEST DATA ---")
print(test_df.head())

# Check missing values
print("\n--- MISSING VALUES ---")

print("\nTrain:")
print(train_df.isnull().sum())

print("\nResolution:")
print(resolution_df.isnull().sum())

print("\nTest:")
print(test_df.isnull().sum())

# Check duplicate rows
print("\n--- DUPLICATE ROWS ---")
print("Train duplicates:", train_df.duplicated().sum())
print("Resolution duplicates:", resolution_df.duplicated().sum())
print("Test duplicates:", test_df.duplicated().sum())

# Check duplicate request IDs
print("\n--- DUPLICATE REQUEST IDs ---")
print("Train:", train_df["request_id"].duplicated().sum())
print("Resolution:", resolution_df["request_id"].duplicated().sum())
print("Test:", test_df["request_id"].duplicated().sum())

# Verify train and resolution IDs
print("\n--- TRAIN & RESOLUTION ID MATCH ---")

train_ids = set(train_df["request_id"])
resolution_ids = set(resolution_df["request_id"])

print("Train IDs missing in resolution:",
    len(train_ids - resolution_ids))

print("Resolution IDs missing in train:",
    len(resolution_ids - train_ids))

# Check test and sample submission alignment
print("\n--- TEST & SUBMISSION ALIGNMENT ---")

print("Same number of rows:",
    len(test_df) == len(submission_df))

print("Same request IDs in same order:",
    test_df["request_id"].reset_index(drop=True).equals(
        submission_df["request_id"].reset_index(drop=True)
    ))

# Final team distribution
print("\n--- FINAL TEAM DISTRIBUTION ---")
print(resolution_df["final_team"].value_counts())

# Initial team distribution
print("\n--- INITIAL TEAM DISTRIBUTION ---")
print(train_df["team_label"].value_counts())


# Normalize old team names to current team names

team_mapping = {
    "Installations": "Installs & Demo",
    "Consumables": "Filters & Consumables"
}

resolution_df["final_team_clean"] = (
    resolution_df["final_team"].replace(team_mapping)
)

# Verify updated team distribution
print("\n--- NORMALIZED FINAL TEAM DISTRIBUTION ---")

print(resolution_df["final_team_clean"].value_counts())

# Check number of unique teams
print("\nTotal current teams:",
    resolution_df["final_team_clean"].nunique())

# Display all current team names
print("\nCurrent team names:")
print(sorted(resolution_df["final_team_clean"].unique()))


# Prepare final training dataset

print("\n--- PREPARING TRAINING DATASET ---")

# Merge training data with resolution data
model_df = train_df.merge(
    resolution_df[["request_id", "final_team_clean"]],
    on="request_id",
    how="inner"
)

# Select input features and target
feature_columns = [
    "created_at_ist",
    "channel",
    "product_family",
    "warranty_status",
    "request_text",
    "source"
]

X = model_df[feature_columns]
y = model_df["final_team_clean"]

# Display dataset information
print("\nModel dataset shape:", model_df.shape)

print("\nInput features:")
print(X.head())

print("\nTarget labels:")
print(y.head())

print("\nTarget distribution:")
print(y.value_counts())

print("\nInput feature shape:", X.shape)
print("Target shape:", y.shape)
