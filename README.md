# Air Quality Prediction — Flask Prototype

A Python and Flask prototype that combines pollutant measurements from the OpenWeatherMap Air Pollution API with a trained Random Forest regression pipeline to estimate an air-quality index.

> **Important:** This repository is an experimental prototype, not a validated public-health advisory service. Its current conversion from OpenWeatherMap's 1–5 air-pollution category to a 0–500 AQI value is a rough linear mapping and is not equivalent to CPCB AQI methodology.

## How it works

1. A user submits a city through the Flask form.
2. The application looks up the city's coordinates.
3. It retrieves pollutant measurements from the air-pollution endpoint.
4. It builds a feature row and passes it to the saved scikit-learn model.
5. The page displays the derived current category and model prediction.

## Model training

The training script:

- Loads `data/city_day.csv`.
- Removes rows without an AQI target.
- Drops the Xylene feature because of missing data.
- Fills remaining numeric missing values with medians.
- One-hot encodes the city feature.
- Trains a Random Forest regressor.
- Reports R² and mean absolute error on a random holdout split.
- Saves the fitted pipeline as `aqi_model.pkl`.

## Technology

- Python
- Flask
- pandas and NumPy
- scikit-learn
- joblib
- Requests
- OpenWeatherMap API

## Project structure

- `app.py` — Flask application and live API requests
- `train.py` — model training and evaluation
- `predict.py` — prediction helper
- `templates/index.html` — HTML form and results page
- `data/city_day.csv` — expected training dataset (not included in every checkout)
- `aqi_model.pkl` — generated model artifact; excluded from Git

## Local setup

1. Create and activate a Python virtual environment.
2. Install Flask, requests, pandas, scikit-learn, and joblib.
3. Obtain the training dataset and place it at `data/city_day.csv`.
4. Train the model with `python train.py`.
5. Configure a valid OpenWeatherMap API credential securely.
6. Start the Flask application with `python app.py`.

The current application source still has hardcoded API configuration and development-server settings. Do not deploy it publicly or commit replacement credentials until those implementation issues are fixed.

## Known limitations and required engineering work

- Replace the 1–5 to 0–500 linear mapping with a scientifically valid, pollutant-specific AQI calculation aligned to the intended jurisdiction.
- Use HTTPS, request timeouts, status-code checks, and robust API error handling.
- Load credentials from environment variables or a secrets manager.
- Disable Flask debug mode outside local development.
- Validate model features and training/inference preprocessing consistency.
- Use time-aware or city-aware evaluation where appropriate; a random split can overstate generalization.
- Add tests and document the dataset's provenance and license.
- Provide clear uncertainty and avoid presenting predictions as medical advice.

## Author

**Manu Shankar** — [GitHub](https://github.com/manushankar008) · [LinkedIn](https://www.linkedin.com/in/manu-shankar-1607ma2005)
