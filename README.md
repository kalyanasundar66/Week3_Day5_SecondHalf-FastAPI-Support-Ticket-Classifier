# FastAPI Support Ticket Classifier

A machine learning API that classifies customer support tickets by
category and priority using trained Scikit-learn models, FastAPI, and
Pydantic.

## 1. Project Overview

This project serves the trained support ticket classification models
through a REST API.

The API supports:

-   Single ticket prediction.
-   Category prediction.
-   Priority prediction.
-   Category confidence score.
-   Health monitoring.
-   Batch ticket prediction.
-   Input validation using Pydantic.
-   Automated API testing using FastAPI TestClient.

## 2. Technologies Used

-   Python 3.14.10
-   FastAPI
-   Uvicorn
-   Scikit-learn
-   Joblib
-   NumPy
-   Pydantic
-   Pytest
-   HTTPX

## 3. Project Structure

``` text
FastAPI_Support_Ticket_Classifier/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── services/
│       └── __init__.py
│
├── models/
│   └── baseline_models.joblib
│
├── tests/
│   └── test_api.py
│
├── results/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Trained Models

The project reuses the trained baseline models from Task 1.

The file `models/baseline_models.joblib` contains:

  Model            Purpose
  ---------------- ------------------------------
  Category model   Predicts the ticket category
  Priority model   Predicts the ticket priority

The models are loaded once during FastAPI application startup using the
lifespan mechanism.

They are not reloaded for every prediction request.

## 5. API Endpoints

  Method   Endpoint           Description
  -------- ------------------ -----------------------------------
  GET      `/health`          Checks API and model availability
  POST     `/predict`         Predicts one support ticket
  POST     `/predict-batch`   Predicts multiple tickets

Interactive API documentation is available at `/docs`.

## 6. Installation and Setup

### Step 1: Clone the repository

``` powershell
git clone https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier.git

cd Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier
```

### Step 2: Create a virtual environment

``` powershell
python -m venv .venv
```

### Step 3: Activate the environment

``` powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

``` powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

## 7. Run the FastAPI Application

Start the server:

``` powershell
uvicorn app.main:app --reload
```

Application URL:

``` text
http://127.0.0.1:8000
```

Swagger documentation:

``` text
http://127.0.0.1:8000/docs
```

Health endpoint:

``` text
http://127.0.0.1:8000/health
```

## 8. API Usage Examples

### A. Health Check

Request:

``` bash
curl http://127.0.0.1:8000/health
```

Example response:

``` json
{
  "status": "healthy",
  "models_loaded": true
}
```

### B. Single Ticket Prediction

Request:

``` bash
curl -X POST "http://127.0.0.1:8000/predict" \
-H "Content-Type: application/json" \
-d '{"text": "I was charged twice for my subscription"}'
```

Actual example response from this project:

``` json
{
  "category": "Billing",
  "priority": "Low",
  "confidence": 0.3006
}
```

The confidence represents the maximum predicted category probability. It
is not a separately calibrated confidence score.

### C. Empty Input Validation

Request:

``` bash
curl -X POST "http://127.0.0.1:8000/predict" \
-H "Content-Type: application/json" \
-d '{"text": ""}'
```

Expected HTTP status:

``` text
422 Unprocessable Entity
```

Empty or whitespace-only ticket text is rejected by Pydantic validation.

### D. Batch Prediction

Request:

``` bash
curl -X POST "http://127.0.0.1:8000/predict-batch" \
-H "Content-Type: application/json" \
-d '{
  "tickets": [
    {"text": "I was charged twice for my subscription"},
    {"text": "I cannot log into my account"},
    {"text": "My order has not arrived yet"},
    {"text": "The application keeps crashing"}
  ]
}'
```

Actual prediction results:

  Ticket                 Category            Priority     Confidence
  ---------------------- ------------------- ---------- ------------
  Charged twice          Billing             Low              0.3006
  Cannot log in          Account Access      Low              0.3248
  Order not arrived      Shipping            Low              0.2724
  Application crashing   Technical Support   Low              0.2870

The batch endpoint returns a list of predictions and the total number of
processed tickets.

## 9. Automated Testing

The API is tested using FastAPI TestClient and Pytest.

Run the tests:

``` powershell
python -m pytest -v
```

### Test Cases

  Test                             Purpose
  -------------------------------- ------------------------------------
  `test_health_endpoint`           Checks API health
  `test_predict_valid_ticket`      Checks valid prediction
  `test_predict_empty_text`        Checks empty text validation
  `test_predict_whitespace_text`   Checks whitespace validation
  `test_predict_batch`             Checks multiple ticket predictions
  `test_predict_missing_text`      Checks missing input validation

### Test Results

``` text
========================== test session starts ===========================

tests/test_api.py::test_health_endpoint PASSED
tests/test_api.py::test_predict_valid_ticket PASSED
tests/test_api.py::test_predict_empty_text PASSED
tests/test_api.py::test_predict_whitespace_text PASSED
tests/test_api.py::test_predict_batch PASSED
tests/test_api.py::test_predict_missing_text PASSED

====================== 6 passed, 1 warning ======================
```

All six automated tests passed.

A Starlette deprecation warning was reported by the installed TestClient
dependency combination. It did not affect test execution.

## 10. Model Serving Architecture

``` text
             Client / User
                   |
                   v
              FastAPI API
                   |
          Pydantic Validation
                   |
          +--------+--------+
          |                 |
          v                 v
      /predict         /predict-batch
          |                 |
          +--------+--------+
                   |
                   v
          Loaded ML Models
                   |
          +--------+--------+
          |                 |
          v                 v
     Category Model    Priority Model
          |                 |
          +--------+--------+
                   |
                   v
          Prediction Response
```

## 11. Key Concepts Demonstrated

-   Machine learning model serving.
-   REST API development using FastAPI.
-   Pydantic request validation.
-   Model loading during application startup.
-   Category and priority prediction.
-   Prediction confidence calculation.
-   Batch inference.
-   Automated API testing using TestClient.
-   API documentation using Swagger UI.

## 12. Conclusion

Successfully developed a FastAPI-based support ticket classification
service using trained machine learning models.

The application provides single-ticket and batch prediction, category
and priority classification, confidence scores, health monitoring, and
Pydantic input validation.

All six automated API tests passed successfully.

**Assignment:** Week 3 -- Day 5 -- Second Half -- Task 2: FastAPI
Endpoint and Demo.

## 13. Demo and API Verification

Use this checklist for the five-minute assignment demonstration.

### A. Start the API

In PowerShell, from the project root:

``` powershell
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Keep this terminal running. Use a second PowerShell terminal for the
requests below.

### B. Verify API health

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method Get
```

Expected: a healthy status and confirmation that the models are loaded.

### C. Predict one support ticket

``` powershell
$body = @{
    text = "I was charged twice for my subscription"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/predict" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

The response contains `category`, `priority`, and `confidence`. Exact
prediction values are produced by the trained models and may differ from
illustrative values in the assignment brief.

### D. Verify empty-text validation

``` powershell
$body = @{
    text = ""
} | ConvertTo-Json

try {
    Invoke-RestMethod `
        -Uri "http://127.0.0.1:8000/predict" `
        -Method Post `
        -ContentType "application/json" `
        -Body $body
}
catch {
    Write-Host "Expected validation response:"
    Write-Host $_.ErrorDetails.Message
}
```

Expected HTTP status: `422 Unprocessable Entity`.

### E. Predict multiple tickets (bonus)

``` powershell
$body = @{
    tickets = @(
        @{ text = "I was charged twice for my subscription" },
        @{ text = "I cannot log into my account" },
        @{ text = "My order has not arrived yet" },
        @{ text = "The application keeps crashing" }
    )
} | ConvertTo-Json -Depth 5

$response = Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/predict-batch" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body

$response | ConvertTo-Json -Depth 5
```

Expected: a `predictions` list containing one result per ticket and a
`total` count.

### F. Run the automated tests

``` powershell
python -m pytest -v
```

Latest verified test result:

``` text
6 passed, 1 warning
```

The six tests cover the health endpoint, valid prediction, empty text,
whitespace-only text, batch prediction, and missing text. The reported
Starlette deprecation warning did not cause a test failure.

### Five-minute presentation outline

  -----------------------------------------------------------------------
  Time                                Demonstration
  ----------------------------------- -----------------------------------
  0:00--0:45                          Introduce the project and show its
                                      structure and model artifact

  0:45--1:30                          Explain FastAPI, Pydantic
                                      validation, and startup model
                                      loading

  1:30--2:30                          Demonstrate `GET /health` and
                                      `POST /predict`

  2:30--3:15                          Demonstrate empty input returning
                                      HTTP 422

  3:15--4:00                          Demonstrate the bonus
                                      `POST /predict-batch`

  4:00--4:40                          Show the six passing automated
                                      tests

  4:40--5:00                          Show the GitHub repository and
                                      summarize the implementation
  -----------------------------------------------------------------------

## 14. GitHub Pull Request Workflow and Status

The feature branch `feature/fastapi-demo` was pushed to GitHub and Pull
Request #1 was created.

-   **Pull Request:** [FastAPI Support Ticket Classifier - API
    Demo](https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier/pull/1)
-   **Base branch:** `main`
-   **Source branch:** `feature/fastapi-demo`
-   **Merge status:** Successfully merged into `main`.
-   **Local synchronization:** The local `main` branch was pulled from
    `origin/main` successfully.

The merge is confirmed by the GitHub screenshot showing "Pull request
successfully merged and closed." A separate reviewer approval is not
documented in this README.

Repository:
https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier

## 15. Final Submission Checklist

-   [x] `POST /predict` accepts ticket text and returns category,
    priority, and confidence.
-   [x] Category and priority models load once during application
    startup.
-   [x] Pydantic validates input; empty and whitespace-only text return
    HTTP 422.
-   [x] `GET /health` is implemented and verified.
-   [x] FastAPI TestClient tests are included.
-   [x] All six automated tests passed.
-   [x] README includes setup instructions and API request examples.
-   [x] Bonus `POST /predict-batch` is implemented and tested.
-   [x] Feature branch pushed to GitHub.
-   [x] Pull Request #1 merged into `main`.
-   [x] Local `main` branch synchronized with `origin/main`.
-   [x] Health, single prediction, and batch prediction demonstrated in
    Swagger UI.
-   [ ] Deliver the five-minute presentation to the trainer.

**Presentation status:** The API demonstrations and five-minute
presentation outline are documented above. Mark the final item complete
only after you have actually delivered the presentation to your trainer.

**Pull Request:**
https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier/pull/1
