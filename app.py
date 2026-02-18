from flask import Flask, render_template, request
import requests
import pandas as pd
import joblib

app = Flask(__name__)

# Load your trained ML model
model = joblib.load("aqi_model.pkl")

API_KEY = "0bfc81d7d4cd848c927cd0259df04eae"

# Convert OpenWeatherMap AQI 1-5 scale to rough 0-500 scale (optional, can skip)
def scale_aqi(owm_aqi):
    return (owm_aqi - 1) * 125  # 1->0, 2->125, ..., 5->500

def aqi_label(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"


def get_pollutants(city):
    # Step 1: Get lat/lon from city
    geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    geo_response = requests.get(geo_url).json()

    if not geo_response:
        return None

    lat = geo_response[0]["lat"]
    lon = geo_response[0]["lon"]

    # Step 2: Get air pollution data
    pollution_url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
    pollution_response = requests.get(pollution_url).json()

    if "list" not in pollution_response or len(pollution_response["list"]) == 0:
        return None

    components = pollution_response["list"][0]["components"]
    owm_aqi = pollution_response["list"][0]["main"]["aqi"]

    return {
        "City": city,
        "PM2.5": components.get("pm2_5", 0),
        "PM10": components.get("pm10", 0),
        "NO": components.get("no", 0),
        "NO2": components.get("no2", 0),
        "NOx": components.get("no", 0) + components.get("no2", 0),
        "NH3": components.get("nh3", 0),
        "CO": components.get("co", 0),
        "SO2": components.get("so2", 0),
        "O3": components.get("o3", 0),
        "Benzene": 0,
        "Toluene": 0,
        "Current_AQI": scale_aqi(owm_aqi)
    }

@app.route("/", methods=["GET", "POST"])
def index():
    city = None
    current_aqi = None
    predicted_aqi = None
    current_label = None
    predicted_label = None

    error = None

    if request.method == "POST":
        city = request.form["city"]
        data = get_pollutants(city)

        if data is None:
            error = "City not found or API issue."
        else:
            current_aqi = round(data.pop("Current_AQI"), 2)  # remove from dict for model input
            df = pd.DataFrame([data])
            predicted_aqi = round(model.predict(df)[0], 2)
            current_label = aqi_label(current_aqi)
            predicted_label = aqi_label(predicted_aqi)


    return render_template("index.html",
                       city=city,
                       current_aqi=current_aqi,
                       predicted_aqi=predicted_aqi,
                       current_label=current_label,
                       predicted_label=predicted_label,
                       error=error)

if __name__ == "__main__":
    app.run(debug=True)
