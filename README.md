# Kestrel Home – AI-Powered Service Request Routing

An AI-assisted service request routing prototype that predicts the most appropriate service team from customer request details and provides employee-readable explanations.

## Business Problem

Customer requests can be routed to the wrong service team, causing internal transfers and additional customer contacts.

The estimated cost of one misroute is ₹565:
- ₹305 internal transfer cost
- ₹260 additional customer contact cost

## Solution

This project uses machine learning to recommend one of seven service teams:

1. Installs & Demo
2. Repairs
3. Filters & Consumables
4. Billing
5. Returns & Replacement
6. Warranty Claims
7. Product Advice

The system includes:
- Text preprocessing and TF-IDF features
- Structured feature encoding
- Logistic Regression classification
- Prediction confidence
- Employee-readable routing explanations
- FastAPI prediction endpoint
- Streamlit employee interface
- Validation and error analysis
- Test-set prediction generation

## Model Performance

Chronological validation results:

| Metric | Result |
|---|---:|
| Training records | 8,657 |
| Validation records | 2,165 |
| Accuracy | 82.22% |
| Error rate | 17.78% |
| Correct predictions | 1,780 |
| Incorrect predictions | 385 |

The model was trained using historical resolved-team labels, not the original vendor bot queue labels.

The validation accuracy does not guarantee hidden-test accuracy.

## Technology Stack

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- FastAPI
- Streamlit
- Joblib

## Project Structure

```text
Kestrel Home Service Routing/
│
├── data/
│   ├── train.csv
│   ├── test_unlabelled.csv
│   ├── resolution_log.csv
│   ├── teams.csv
│   └── sample_submission.csv
│
├── models/
│   └── best_model.pkl
│
├── src/
│   ├── data_exploration.py
│   ├── data_preprocessing.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── predict.py
│   ├── explain_prediction.py
│   └── generate_predictions.py
│
├── app/
│   ├── main.py
│   └── streamlit_app.py
│
├── tests/
│   └── test_api.py
│
├── evidence/
│   ├── confusion_matrix.csv
│   ├── error_analysis.csv
│   ├── evaluation_report.csv
│   └── evaluation_report.txt
│
├── screenshots/
│   ├── input/
│   │   ├── input_form.png
│   │   └── input_form1.png
│   │
│   └── output/
│       └── prediction_result.png
│
├── docs/
│   ├── business_memo.md
│   ├── email-thread.txt
│   ├── ops-policy.pdf
│   └── README.txt
│
├── predictions.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Application Screenshots

### 1. Input Form

The Streamlit interface allows employees to enter customer request details.

![Input Form](screenshots/input/input_form.png)
![Input Form](screenshots/input/input_form1.png)

### 2. Prediction Output

The application displays the predicted service team, confidence score, and employee-readable explanations.

![Prediction Result](screenshots/output/prediction_result.png)

## Run the Project

### Prerequisites

- Python 3.11 or compatible version
- pip

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Kestrel Home Service Routing"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start FastAPI

Open the first terminal and run:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 4. Start Streamlit UI

Open a second terminal and run:

```bash
python -m streamlit run app/streamlit_app.py
```

The Streamlit interface will open in your browser.

The interface sends customer request details to the FastAPI endpoint and displays the recommended service team, confidence score, and employee-readable reasons.

## Generate Test Predictions

Run:

```bash
python src/generate_predictions.py
```

The generated predictions are saved as `predictions.csv` in the project root.

The output contains:
- request_id
- team

The script validates the expected columns, row count, request ID order, and valid service team names.

## Run API Tests

Run:

```bash
python tests/test_api.py
```

The tests check:
- API health endpoint
- Prediction endpoint
- Valid predicted service team
- Confidence score range
- Employee-readable reasons

## Evidence and Evaluation

The `evidence/` directory contains:
- Model evaluation report
- Classification performance results
- Confusion matrix
- Error analysis

Validation accuracy: 82.22%

Validation error rate: 17.78%

Estimated validation misrouting cost exposure:

385 incorrect predictions × ₹565 = ₹2,17,525.

This is an estimate based on the supplied cost assumption, not measured savings or actual financial loss.

## Limitations

- Validation accuracy does not guarantee hidden-test accuracy.
- Some service categories are confused by the model.
- Low-confidence predictions require manual review.
- Confidence scores are model probabilities, not guaranteed accuracy estimates.
- Employee-readable reasons are generated using keyword-based explanation rules.
- The prototype is designed for employee decision support, not autonomous routing.

## Responsible Use

Final service routing decisions should be reviewed by an employee, particularly when model confidence is low.

The system should be evaluated through a controlled pilot before any production deployment.