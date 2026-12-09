from datetime import date, timedelta
import pandas as pd
import os
from dotenv import load_dotenv
from classification import classify
from industry_mapping import industry_assignment
load_dotenv()  # Load environment variables from .env file
app = FastAPI(title="Industrial Thermal Intelligence API")
from twilio import send_sms
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Keep your API key in .env in the real project
MAP_KEY = os.getenv("FIRMS_MAP_KEY")

BBOX = "68,6,98,38"
SOURCE = "VIIRS_NOAA21_NRT"


class Pipeline:
       
    def __init__(self, steps=[]):
        self.steps = steps

    def run(self, data):
        for step in self.steps:
            data = step(data)
        return data
    

def get_firms_data(data=None):
    if(data is not None and isinstance(data, pd.DataFrame)):
        return data
    end = date.today()
    start = end - timedelta(days=30)

    dfs = []
    current = start

    while current < end:

        url = (
            f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/"
            f"{MAP_KEY}/{SOURCE}/{BBOX}/5/{current.isoformat()}"
        )

        print("Downloading:", url)

        try:
            df = pd.read_csv(url)
            dfs.append(df)

        except Exception as e:
            print("Error:", e)

        current += timedelta(days=5)

    if not dfs:
        return pd.DataFrame()

    fires = (
        pd.concat(dfs, ignore_index=True)
        .drop_duplicates()
    )

    return fires


# --------------------------------------------------
# Home
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Industrial Thermal Intelligence API is running"
    }


# --------------------------------------------------
# Get FIRMS data
# --------------------------------------------------
import pandas as pd

df = pd.DataFrame([
    [22.33398, 82.65334, 303.94, 0.45, 0.63, "2024-09-20", 1923, "N20", "VIIRS", "n", 2, 288.54, 0.7, "N", 2],
    [22.21592, 84.84150, 302.99, 0.32, 0.55, "2024-09-20", 1923, "N20", "VIIRS", "n", 2, 288.00, 0.57, "N", 0],
    [23.16899, 82.34209, 309.44, 0.48, 0.64, "2024-09-20", 1923, "N20", "VIIRS", "n", 2, 287.77, 1.9, "N", 2],
    [20.86433, 84.99023, 305.75, 0.60, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 286.63, 2.9, "N", 2],
    [20.76257, 85.29271, 304.06, 0.57, 0.52, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 283.25, 1.43, "N", 2],
    [20.78539, 85.26176, 306.83, 0.58, 0.52, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 283.07, 1.48, "N", 2],
    [20.78599, 85.25623, 304.04, 0.58, 0.52, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 282.74, 1.48, "N", 2],
    [20.79019, 85.26244, 304.26, 0.58, 0.52, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 283.13, 1.48, "N", 2],
    [20.79677, 85.29133, 303.65, 0.58, 0.52, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 283.45, 1.35, "N", 0],
    [20.88523, 84.98099, 314.22, 0.60, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 287.01, 3.56, "N", 2],
    [20.86679, 84.99062, 307.14, 0.60, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 287.02, 2.69, "N", 2],
    [20.88761, 84.98134, 312.70, 0.60, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 286.28, 3.84, "N", 2],
    [20.96589, 85.17142, 312.88, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 285.41, 3.85, "N", 2],
    [20.97075, 85.17200, 315.52, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 285.73, 2.18, "N", 2],
    [20.97560, 85.17255, 303.15, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 284.49, 2.18, "N", 2],
    [20.96435, 85.17214, 312.28, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 285.55, 4.58, "N", 2],
    [20.96921, 85.17271, 307.98, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 284.74, 2.27, "N", 2],
    [20.96981, 85.16698, 310.57, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 284.97, 2.27, "N", 2],
    [20.97406, 85.17329, 308.15, 0.59, 0.53, "2024-09-20", 1924, "N20", "VIIRS", "n", 2, 284.48, 2.27, "N", 2]
], columns=[
    "latitude",
    "longitude",
    "bright_ti4",
    "scan",
    "track",
    "acq_date",
    "acq_time",
    "satellite",
    "instrument",
    "daynight",
    "version",
    "bright_ti5",
    "frp",
    "confidence",
    "predicted_class"
])

@app.get("/firms")
def get_firms():

    fires = get_firms_data()
    
    if fires.empty:
        return {
            "status": "error",
            "message": "No FIRMS data found",
            "count": 0,
            "data": []
        }

    # Convert NaN to None so JSON works properly
    fires = fires.where(pd.notnull(fires), None)

    return {
        "status": "success",
        "count": len(fires),
        "data": fires.to_dict(orient="records")
    }

# @app.get("/classify"):
# def classify_endpoint(data: dict):
#         return classify(data)

@app.post("/pipeline")
def run_pipeline():

    
    pipeline = Pipeline(steps=[
        get_firms_data, classify,industry_assignment
    ])
    result = pipeline.run(df)
    return {
        "status": "success",
        "result": result
    }


@app.get("/daily-report")
def daily_report():
    fires = get_firms_data()

    if fires.empty:
        return {
            "status": 0,
            "message": "No FIRMS data found for the daily report.",
            "report_date": date.today().isoformat(),
            "total_anomalies": 0,
            "assigned_industries": 0,
            "industries": {},
            "incidents": []
        }

    classified = classify(fires)
    incidents = industry_assignment(classified)

    if isinstance(incidents, str):
        incidents = []

    industries = {}
    for incident in incidents:
        details = incident.get("industry_details", {})
        mine_name = details.get("mine_name")

        if mine_name:
            industries[mine_name] = industries.get(mine_name, 0) + 1

    report_date = date.today().isoformat()
    if "acq_date" in fires.columns and not fires["acq_date"].empty:
        report_date = str(fires["acq_date"].max())

    return {
        "status": 1,
        "report_date": report_date,
        "total_anomalies": len(incidents),
        "assigned_industries": sum(industries.values()),
        "industries": industries,
        "incidents": incidents
    }



class SMSRequest(BaseModel):
    phone_number: str
    message: str


@app.post("/send-sms")
def send_sms_endpoint(request: SMSRequest):

    try:

        result = send_sms(
            request.phone_number,
            request.message
        )

        return {
            "status": "success",
            "to": request.phone_number,
            "message": request.message,
            "twilio": result
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# @app.post("/pipeline")
# def run_pipeline():
#     #  assign_industry,
#     #         persistence,
#     #         anomaly,
#     #         risk
#     pipeline = Pipeline([
#         get_firms_data,classify,
#     ])
#     result = pipeline.run()

#     return {
#         "status": "success",
#         "result": result
#     }

# --------------------------------------------------
# Run server
# --------------------------------------------------

# Run:
# uvicorn api:app --reload