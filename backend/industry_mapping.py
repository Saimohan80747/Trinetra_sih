import json
from pathlib import Path
from shapely.geometry import Point, shape
import pandas as pd
import geojson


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

BASE_DIR = Path(__file__).resolve().parent  # → backend/

geojson_path = BASE_DIR / "database" / "industries" / "india_mining_lease_boundaries.geojson"
def load_geojson(geojson_path):
    with geojson_path.open("r", encoding="utf-8") as file:
        data = json.load(file)
        return data

def industry_assignment(df):
    type_check = isinstance(df, pd.DataFrame)
    if not type_check:
        return df
    data = load_geojson(geojson_path)

    results = []

    for _, row in df.iterrows():

        lat = row["latitude"]
        lon = row["longitude"]

        point = Point(lon, lat)

        industry_details = {}

        for feature in data["features"]:

            geometry = shape(feature["geometry"])

            if geometry.covers(point):

                properties = feature["properties"]

                industry_details = {
                    "gid": properties["gid"],
                    "mine_name": properties["mine_name"],
                    "mineral_name": properties["mineral_na"],
                    "state": properties["state"],
                    "district": properties["district"],
                    "mine_code": properties["mine_code"]
                }

                break

        results.append({
            "latitude": lat,
            "longitude": lon,
            "bright_ti4": row["bright_ti4"],
            "frp": row["frp"],
            "predicted_class": row["predicted_class"],
            "industry_details": industry_details
        })

    if not results:
        return "No points classified as industrial thermal anomalies."
    return results

