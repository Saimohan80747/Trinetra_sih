import pandas as pd
from datetime import date, timedelta

MAP_KEY = "c61863cec70adb7723790318336299b9"
BBOX = "68,6,98,38"
SOURCE = "VIIRS_NOAA21_NRT"

end = date.today()
start = end - timedelta(days=30)

dfs = []

current = start

while current < end:
    url = (
        f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/"
        f"{MAP_KEY}/{SOURCE}/{BBOX}/5/{current.isoformat()}"
    )
    type(url)
    print("Downloading:", url)
    dfs.append(pd.read_csv(url))
    current += timedelta(days=5)

fires = (
    pd.concat(dfs, ignore_index=True)
      .drop_duplicates()
)
print(fires.head())

# fires.to_csv("india_viirs_noaa21_last30days.csv", index=False)

# print(f"Downloaded {len(fires)} fire records.")

# import os

# print("Saved to:")
# print(os.path.abspath("india_viirs_noaa21_last30days.csv"))

# fires.to_csv(
#     r"C:\Users\Desktop\india_viirs_noaa21_last30days.csv",
#     index=False
# )