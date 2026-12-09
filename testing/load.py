import json
from pathlib import Path
from turtle import shape
import json
from pathlib import Path
from shapely.geometry import Point, shape

geojson_path = Path("backend/database/industries/india_mining_lease_boundaries.geojson")
with geojson_path.open("r", encoding="utf-8") as file:
    data = json.load(file)
    print(data["features"][0]["properties"]["mine_name"])

for idx, row in df.iterrows():
        lon = row["longitude"]
        lat = row["latitude"]
        point = Point(lon, lat)  # longitude first, latitude second

        for feature in data["features"]:
            properties = feature["properties"]
            geometry = shape(properties["geometry"])

            if geometry.covers(point):
                return {
                    "mine_name": feature["properties"]["mine_name"],
                    "mineral_name": feature["properties"]["mineral_na"],
                    "state": feature["properties"]["state"],
                    "district": feature["properties"]["district"],
                    "mine_code": feature["properties"]["mine_code"],
                }
   