import re
import pandas as pd


def clean_text(text):
    """Clean customer request text."""
    
    text = str(text).lower()
    
    # Replace request/order identifiers
    text = re.sub(r"\bsr\d+\b", " REQUEST_ID ", text)
    text = re.sub(r"\bko\d+\b", " ORDER_ID ", text)
    
    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()
    
    return text


def prepare_features(df):
    """Prepare structured and text features."""
    
    df = df.copy()
    
    # Clean request text
    df["cleaned_text"] = df["request_text"].apply(clean_text)
    
    # Convert creation date into datetime
    df["created_at_ist"] = pd.to_datetime(
        df["created_at_ist"],
        errors="coerce"
    )
    
    # Extract date and time features
    df["hour"] = df["created_at_ist"].dt.hour
    df["day_of_week"] = df["created_at_ist"].dt.dayofweek
    df["month"] = df["created_at_ist"].dt.month
    
    # Select model features
    feature_columns = [
        "cleaned_text",
        "channel",
        "product_family",
        "warranty_status",
        "source",
        "hour",
        "day_of_week",
        "month"
    ]
    
    return df[feature_columns]


if __name__ == "__main__":
    print("Data preprocessing module loaded successfully.")

