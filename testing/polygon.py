# def is_inside_polygon(polygon, lat, lon):
#     """
#     Ray Casting Algorithm - Point in Polygon
#     polygon: list of [longitude, latitude] pairs
#     lat, lon: query point coordinates
#     """
#     n = len(polygon)
#     inside = False
#     j = n - 1  # previous vertex

#     for i in range(n):
#         xi, yi = polygon[i][0], polygon[i][1]  # [lon, lat]
#         xj, yj = polygon[j][0], polygon[j][1]

#         # Ray crossing condition
#         intersects = ((yi > lon) != (yj > lon)) and \
#                      (lat < (xj - xi) * (lon - yi) / (yj - yi) + xi)

#         if intersects:
#             inside = not inside
#         j = i

#     return inside


# # Your polygon
# polygon = [
#     [79.75968064178355, 14.153085135850077],
#     [79.75934054263963, 14.151414195564913],
#     [79.75751980546968, 14.151855714894326],
#     [79.75830024063303, 14.153529929995857],
#     [79.75968064178355, 14.153085135850077]
# ]

# # Test points
# test_points = [
#     (79.75870, 14.15260),   # likely INSIDE
#     (79.76000, 14.15000),   # likely OUTSIDE
#     (79.75800, 14.15200),   # likely INSIDE
# ]

# for lat, lon in test_points:
#     result = is_inside_polygon(polygon, lat, lon)
#     print(f"Point ({lat}, {lon}) → Inside: {result}")


# #  xgboost_pred=xgboost_model.predict(features)
# #     lightgbm_pred=lightgbm_model.predict(features)
# #     random_forest_pred=random_forest_model.predict(features)


import json
from shapely.geometry import Point, shape


# Load GeoJSON
# GEOJSON_PATH = "backend/database/industries/india_mining_lease_boundaries.geojson"

# with open(GEOJSON_PATH, "r", encoding="utf-8") as file:
#     geojson_data = json.load(file)


# Store industries
industries = []
geojson_data = [
    {
        "gid": 63,
        "mine_code": "62APR15017",
        "mineral_na": "Vermiculite",
        "end_use": "Non_Captive",
        "type_miner": "ML",
        "mode_of_gr": "Pre_Auction",
        "mine_name": "KANDALI VERMICULITE (3237 ha)",
        "survey_num": "-",
        "lease_area": 3.237,
        "name_of_le": "B.KOTESWARA RAO",
        "pin_code": 0.0,
        "mobile": "-",
        "email_id": "bollinenikoteswararao@gmail.com",
        "state": "ANDHRA PRADESH",
        "district": "SPSR Nellore",
        "taluka": "Gudur",
        "mineral_ca": "MAJOR",
        "dispatches_tons_1920_2021_2122": "NA",
        "ibm_regist": "IBM/5338/2011",
        "method_of_": "Opencast",
        "address": "-",
        "village_na": "Kandali",
        "reg_id": 0,
        "region": "HYDERABAD",
        "psu_privat": "Private",
        "colour_str": 0,
        "name_of_as": "-",
        "ministry_o": "-",
        "net_result": None,
        "class": "Metallic",
        "point": None,
        "line": None,
        "area": 34943.55153051764,
        "calculated_latitude": 14.15259402243105,
        "calculated_longitude": 79.75890437446189,
        "source": "NGDR_MajorLease2022",

        "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [79.75968064178355, 14.153085135850077],
                    [79.75934054263963, 14.151414195564913],
                    [79.75751980546968, 14.151855714894326],
                    [79.75830024063303, 14.153529929995857],
                    [79.75968064178355, 14.153085135850077]
                ]
            ]
        }
    },

    {
        "gid": 203,
        "mine_code": "38APR04020",
        "mineral_na": "Limestone",
        "end_use": "Non_Captive",
        "type_miner": "ML",
        "mode_of_gr": "Pre_Auction",
        "mine_name": "Velpula",
        "survey_num": "-",
        "lease_area": 7.45,
        "name_of_le": "VELPULA KRISHNAVENI",
        "pin_code": 0.0,
        "mobile": "-",
        "email_id": "suresh.9.sdm@gmail.com",
        "state": "ANDHRA PRADESH",
        "district": "YSR KADAPA",
        "taluka": "Pulivendla",
        "mineral_ca": "MAJOR",
        "dispatches_tons_1920_2021_2122": "NA",
        "ibm_regist": "IBM/13675/2012",
        "method_of_": "Opencast",
        "address": "-",
        "village_na": "VEMULA",
        "reg_id": 0,
        "region": "HYDERABAD",
        "psu_privat": "Private",
        "colour_str": 0,
        "name_of_as": "-",
        "ministry_o": "-",
        "net_result": None,
        "class": "Non-Metallic",
        "point": None,
        "line": None,
        "area": 73518.34557645209,
        "calculated_latitude": 14.359884128555752,
        "calculated_longitude": 78.24092844422825,
        "source": "NGDR_MajorLease2022",

        "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [78.24129823149833, 14.360886513698285],
                    [78.24307204590268, 14.35880009985516],
                    [78.23951044484542, 14.358325513017206],
                    [78.23946326739645, 14.360522002509818],
                    [78.24129823149833, 14.360886513698285]
                ]
            ]
        }
    }
]

    geometry = shape(feature["geometry"])
    properties = feature["properties"]

    industries.append({
        "gid": properties.get("gid"),
        "mine_code": properties.get("mine_code"),
        "mine_name": properties.get("mine_name"),
        "mineral": properties.get("mineral_na"),
        "state": properties.get("state"),
        "district": properties.get("district"),
        "geometry": geometry
    })


def find_industry(latitude, longitude):

    # Shapely uses (longitude, latitude)
    point = Point(longitude, latitude)

    for industry in industries:

        if industry["geometry"].covers(point):

            return {
                "gid": industry["gid"],
                "mine_code": industry["mine_code"],
                "mine_name": industry["mine_name"],
                "mineral": industry["mineral"],
                "state": industry["state"],
                "district": industry["district"]
            }

    return None