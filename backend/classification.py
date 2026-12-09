import joblib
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
def classify(df):
    
    # xgboost_model = joblib.load("backend/models/xg_boost/model.pkl")
    # lightgbm_model = joblib.load("models/light_gbm/model.pkl")
    random_forest_model = joblib.load("backend/models/random_forest/model.pkl")
    models = {
        # "xgboost": xgboost_model,
        # "lightgbm": lightgbm_model,
        # "random_forest": random_forest_model
    }

    data = df[['latitude', 'longitude', 'bright_ti4', 'frp']]

    results = []

    pred = random_forest_model.predict(data)
    data['predicted_class'] = pred
    data=data[data['predicted_class'] == 2.0]
    # if(len(data)==0):
    #     return {
    #         "status": 0,
    #         "message": "No points classified as industrial thermal anomalies."
    #     }
        
    return data


classified_data = classify(df)
print(classified_data.shape)
    # for i in range(len(data)):

    #     row = data.iloc[i,]

    #     votes = {
    #         0: [],
    #         1: [],
    #         2: [],
    #         3: []
    #     }

    #     probabilities = {}

    #     # Predictions from all models
    #     for name, model in models.items():

    #         pred = int(model.predict(row)[0])

    #         votes[pred].append(name)

    #     # Majority class
    #     selected_class = max(
    #         votes,
    #         key=lambda c: len(votes[c])
    #     )

    #     # Probability only from models that voted for selected class
    #     for model_name in votes[selected_class]:

    #         model = models[model_name]

    #         prob = model.predict_proba(row)[0]

    #         probabilities[model_name] = float(
    #             prob[selected_class]
    #         )

    # results.append({
    #     "latitude": float(row["latitude"].iloc[0]),
    #     "longitude": float(row["longitude"].iloc[0]),
    #     "class": selected_class,
    #     "models": votes[selected_class],
    #     "probabilities": probabilities
    # })

    # return results