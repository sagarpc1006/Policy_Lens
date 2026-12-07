# Patient Records Insurance Premium Predictor

A small machine-learning application that estimates an insurance premium category from a member profile. It includes a FastAPI prediction service, a Streamlit interface, a trained scikit-learn pipeline, and a notebook describing model training.

> The result is a model estimate, not a monetary premium quote, coverage decision, or financial recommendation.

## Project Overview

The interface collects a profile and sends it to the API. The API validates the input, derives model features, and returns a predicted category with class probabilities. The app does not persist submitted profiles.

```mermaid
flowchart LR
    U[User] -->|Profile fields| F[Streamlit frontend]
    F -->|POST /predict| A[FastAPI backend]
    A --> V[Pydantic validation]
    V --> E[Feature engineering]
    E --> M[model.pkl pipeline]
    M -->|Category and probabilities| A
    A --> F
    F -->|Estimate and chart| U
```

### Components

- `frontend.py`: Streamlit profile form, API status, prediction summary, and probability chart.
- `backend.py`: FastAPI routes, request validation, feature derivation, and model inference.
- `model.pkl`: Serialized scikit-learn preprocessing and classification pipeline loaded at API startup.
- `insurance.csv`: Training data used by the notebook.
- `ml_model.ipynb`: Feature engineering, pipeline training, evaluation, and model serialization workflow.
- `requirements.txt`: Pinned Python dependencies used by the app and notebook.
- `Dockerfile`: Python 3.14 image. The default container command starts the API; the same image can also run the Streamlit frontend.

## Model

The notebook builds a scikit-learn `Pipeline` with a `ColumnTransformer`, `OneHotEncoder` for categorical features, passthrough numeric features, and a `RandomForestClassifier` (`random_state=42`). The notebook uses an 80/20 train/test split (`random_state=1`) and reports accuracy on the held-out set. The checked-in notebook cells are not executed by default; use the existing `model.pkl` for inference.

The model inputs are:

| Feature | Type | Source |
| --- | --- | --- |
| `bmi` | Numeric | Weight divided by height squared |
| `age_group` | Categorical | Age bands: young, adult, middle_aged, senior |
| `lifestyle_risk` | Categorical | Smoker and BMI rules |
| `city_tier` | Numeric/categorical | Tier 1, 2, or 3 city mapping in the backend |
| `income_lpa` | Numeric | Annual income in lakhs per annum |
| `occupation` | Categorical | Member occupation |

The target is `insurance_premium_category`; the current model returns the `High`, `Medium`, or `Low` class probabilities present in its training labels.

## Requirements

- Python 3.14 for the pinned dependency set and provided Docker image.
- The files `backend.py`, `frontend.py`, `model.pkl`, and `requirements.txt` in the project directory.
- Docker Desktop or a Docker Engine installation for container use.

## Run Locally

Create and activate a virtual environment, then install dependencies:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the API in one terminal:

```bash
uvicorn backend:app --host 127.0.0.1 --port 8000 --reload
```

Start the Streamlit interface in another terminal:

```bash
streamlit run frontend.py
```

Open the Streamlit URL printed by the command (normally `http://localhost:8501`). The frontend defaults to `http://127.0.0.1:8000/predict`. To use another API address, set `PREDICTION_API_URL` before starting Streamlit.

## Run with Docker

Build the image from the project root:

```bash
docker build -t patientrecords-api:local .
```

To run both services, create a shared network, start the API, then start the frontend from the same image. The network lets the frontend reach the API by its container name:

```bash
docker network create patientrecords
docker run -d --name patientrecords-api --network patientrecords -p 8000:8000 patientrecords-api:local
docker run --rm --network patientrecords -p 8501:8501 \
  -e PREDICTION_API_URL=http://patientrecords-api:8000/predict \
  patientrecords-api:local streamlit run frontend.py --server.address=0.0.0.0
```

Open `http://localhost:8501` for the frontend. For an API-only run, use `docker run --rm -p 8000:8000 patientrecords-api:local`. Stop and remove the API container and network when finished:

```bash
docker stop patientrecords-api
docker network rm patientrecords
```

## API Reference

### `GET /`

Returns a short API welcome message.

### `GET /health`

Returns API status, model version, and whether the model loaded successfully.

### `POST /predict`

Request JSON:

```json
{
  "age": 30,
  "height": 1.7,
  "weight": 65,
  "income_lpa": 10,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

`age` must be between 1 and 119; `height` must be greater than 0 and below 2.5 metres; `weight` must be greater than 0 and below 120 kg; `income_lpa` must be positive; `smoker` is a boolean; and `occupation` must be one of `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, or `private_job`. City names are trimmed and title-cased by the API.

Response shape:

```json
{
  "response": {
    "predicted_category": "Low",
    "confidence": 0.69,
    "class_probabilities": {
      "High": 0.01,
      "Low": 0.69,
      "Medium": 0.3
    }
  }
}
```

Interactive API documentation is available at `http://localhost:8000/docs` while the API is running.

## Data and Privacy

The application sends the entered profile from Streamlit to the configured FastAPI endpoint for inference. The current backend does not write requests to a database or file. The training dataset and serialized model are included in this repository; review the data's source, permissions, and suitability before redistribution or use with real personal information.