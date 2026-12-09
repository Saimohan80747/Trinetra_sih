from xg_boost.xgboost_model import train_xgboost_model
from light_gbm.lgbm_model import train_lightgbm_model
from random_forest.rf_model import train_random_forest
import pandas as pd

def train_models(X_train_scaled, y_train, X_test_scaled, y_test):
    rf_model, rf_train_acc, rf_val_acc = train_random_forest(X_train_scaled, y_train, X_test_scaled, y_test)
    lgbm_model, lgbm_train_acc, lgbm_val_acc = train_lightgbm_model(X_train_scaled, y_train, X_test_scaled, y_test)
    xgb_model, train_acc, val_acc = train_xgboost_model(X_train_scaled, y_train, X_test_scaled, y_test)

    return {
        "random_forest": rf_model,
        "lightgbm": lgbm_model,
        "xgboost": xgb_model,
        "random_forest_train_accuracy": rf_train_acc,
        "random_forest_validation_accuracy": rf_val_acc,
        "lightgbm_train_accuracy": lgbm_train_acc,
        "lightgbm_validation_accuracy": lgbm_val_acc,
        "xgboost_train_accuracy": train_acc,
        "xgboost_validation_accuracy": val_acc
    }

df = pd.read_csv("backend/database/nasafirms/viirs-jpss1_2024_India.csv")
# Drop rows with any missing values
df.dropna(inplace=True)

# # Verify that null values have been removed
# print("Null values after dropping rows:")
# display(df.isnull().sum())

# Display the new shape of the DataFrame
# print(f"DataFrame shape after dropping nulls: {df.shape}")

# Remove duplicate rows
initial_rows = df.shape[0]
df.drop_duplicates(inplace=True)
final_rows = df.shape[0]

# print(f"Number of duplicate rows removed: {initial_rows - final_rows}")
# print(f"DataFrame shape after removing duplicates: {df.shape}")

X=df[['latitude','longitude','bright_ti4','frp']]
y=df['type']

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


train_results = train_models(X_train_scaled, y_train, X_test_scaled, y_test)
# print("First 5 rows of X_train_scaled:")
# display(pd.DataFrame(X_train_scaled, columns=X_train.columns).head())

# print("\nFirst 5 rows of X_test_scaled:")
# display(pd.DataFrame(X_test_scaled, columns=X_test.columns).head())

