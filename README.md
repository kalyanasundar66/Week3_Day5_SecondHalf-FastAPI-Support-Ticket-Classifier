# FastAPI Support Ticket Classifier

A machine-learning REST API that classifies customer support tickets by **category** and **priority**. The service uses trained Scikit-learn models, FastAPI, Pydantic validation, and automated tests.

## 1. Features

- Single-ticket prediction with `POST /predict`
- Batch prediction with `POST /predict-batch`
- Health monitoring with `GET /health`
- Category, priority, and category-confidence output
- Pydantic request validation (empty and whitespace-only text are rejected)
- Models loaded once during application startup
- Automated API tests using FastAPI `TestClient` and Pytest
- Interactive API documentation through Swagger UI

## 2. Technologies

- Python 3.14.10 (the version used for the recorded test run)
- FastAPI and Uvicorn
- Scikit-learn and Joblib
- NumPy and Pydantic
- Pytest and HTTPX

Use a Python version supported by the package versions in `requirements.txt` if setting up the project on another machine.

## 3. Project structure

```text
FastAPI_Support_Ticket_Classifier/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── services/
├── models/
│   └── baseline_models.joblib
├── results/
├── tests/
│   └── test_api.py
├── .gitignore
├── requirements.txt
├── README.md
└── Week3_Day5_FastAPI_Screen_Demo.mp4
```

The `baseline_models.joblib` artifact contains the trained category and priority models reused from Task 1. The application loads the models during startup using FastAPI's lifespan mechanism rather than reloading them for each request.

## 4. Installation (Windows PowerShell)

### Clone the repository

```powershell
git clone https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier.git
cd Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier
```

### Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, use this for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Run the API

From the project root, with the virtual environment activated:

```powershell
python -m uvicorn app.main:app --reload
```

The local service is available at:

- API base URL: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

Keep the server terminal running while testing the endpoints. Open a **second PowerShell terminal** for the commands in the API examples and test sections. Press `Ctrl+C` in the server terminal to stop the API.

## 6. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Reports API health and whether models are loaded |
| `POST` | `/predict` | Predicts one ticket's category and priority |
| `POST` | `/predict-batch` | Predicts multiple tickets |

### Health check

PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method Get
```

Windows `curl.exe`:

```powershell
curl.exe http://127.0.0.1:8000/health
```

Recorded response:

```json
{
  "status": "healthy",
  "models_loaded": true
}
```

### Single-ticket prediction

Request body:

```json
{
  "text": "I was charged twice for my subscription"
}
```

PowerShell:

```powershell
$body = @{
    text = "I was charged twice for my subscription"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/predict" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

Windows `curl.exe` (use `curl.exe`, not the PowerShell `curl` alias):

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" `
    -H "Content-Type: application/json" `
    --data-raw '{"text":"I was charged twice for my subscription"}'
```

Recorded response from the local model:

```json
{
  "category": "Billing",
  "priority": "Low",
  "confidence": 0.3006
}
```

Prediction values are produced by the trained models and can differ for other inputs or model versions. The `confidence` field represents the maximum predicted category probability; it is not a separately calibrated confidence score.

### Input validation

An empty or whitespace-only `text` value is rejected with HTTP `422 Unprocessable Entity`. A missing `text` field is also covered by the automated tests.

Example invalid request body:

```json
{
  "text": ""
}
```

Try the validation using Windows `curl.exe`:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" `
    -H "Content-Type: application/json" `
    --data-raw '{"text":""}'
```

The API should return a `422` validation response for this request.

### Batch prediction (bonus)

Request body:

```json
{
  "tickets": [
    {"text": "I was charged twice for my subscription"},
    {"text": "I cannot log into my account"},
    {"text": "My order has not arrived yet"},
    {"text": "The application keeps crashing"}
  ]
}
```

PowerShell:

```powershell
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

Windows `curl.exe`:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict-batch" `
    -H "Content-Type: application/json" `
    --data-raw '{"tickets":[{"text":"I was charged twice for my subscription"},{"text":"I cannot log into my account"},{"text":"My order has not arrived yet"},{"text":"The application keeps crashing"}]}'
```

The endpoint returns a prediction for each ticket and a total count. The following are the recorded results from the four-ticket Swagger test:

| Ticket | Category | Priority | Confidence |
|---|---|---|---:|
| Charged twice | Billing | Low | 0.3006 |
| Cannot log in | Account Access | Low | 0.3248 |
| Order not arrived | Shipping | Low | 0.2724 |
| Application crashing | Technical Support | Low | 0.2870 |

## 7. Run automated tests

Run from the project root in a second PowerShell terminal (or stop the server first if needed):

```powershell
python -m pytest tests/ -v
```

The recorded test run completed successfully:

```text
tests/test_api.py::test_health_endpoint PASSED
tests/test_api.py::test_predict_valid_ticket PASSED
tests/test_api.py::test_predict_empty_text PASSED
tests/test_api.py::test_predict_whitespace_text PASSED
tests/test_api.py::test_predict_batch PASSED
tests/test_api.py::test_predict_missing_text PASSED

6 passed, 1 warning
```

The six tests cover health, valid single prediction, empty input, whitespace-only input, batch prediction, and missing input. The recorded run emitted a Starlette deprecation warning related to the installed TestClient dependency combination; it did not cause a test failure.

## 8. Model-serving flow

1. A client sends a request to the FastAPI application.
2. Pydantic validates the request body.
3. The application uses the models loaded during startup.
4. The category and priority models generate predictions.
5. The API returns the prediction result(s) as JSON.

## 9. Concepts demonstrated

- Machine-learning model serving
- REST API development with FastAPI
- Request validation with Pydantic
- Application startup and model lifecycle
- Single and batch inference
- Health checks
- Automated endpoint testing with `TestClient`
- Interactive API documentation with Swagger UI

## 10. Pull request and GitHub status

- Repository: [Week3 Day5 Second Half -- FastAPI Support Ticket Classifier](https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier)
- Pull Request: [PR #1 -- FastAPI Support Ticket Classifier API Demo](https://github.com/kalyanasundar66/Week3_Day5_SecondHalf-FastAPI-Support-Ticket-Classifier/pull/1)
- Feature branch: `feature/fastapi-demo`
- Target branch: `main`
- Status: PR #1 was merged into `main`; local `main` was synchronized with `origin/main`.

A merged pull request is documented here; this README does not claim a separate reviewer approval.

## 11. Demonstration video

The project demonstration video is included in the repository root:

[Watch the FastAPI Screen Demo](Week3_Day5_FastAPI_Screen_Demo.mp4)

The video is a project walkthrough covering the API, endpoints, validation, tests, and repository.

## 12. Assignment completion checklist

- [x] `POST /predict` accepts ticket text and returns category, priority, and confidence.
- [x] Models are loaded once during application startup.
- [x] Pydantic validates input; empty and whitespace-only text are rejected.
- [x] `GET /health` is implemented and tested.
- [x] At least four automated tests are included; six tests passed in the recorded run.
- [x] README includes setup instructions, PowerShell examples, and Windows `curl.exe` examples.
- [x] Bonus `POST /predict-batch` is implemented and tested.
- [x] Pull Request #1 was merged into `main`.
- [x] Demonstration video is included in the repository.

**Assignment:** Week 3 -- Day 5 -- Second Half -- Task 2: FastAPI Endpoint and Demo.
