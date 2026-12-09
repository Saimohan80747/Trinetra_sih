import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib




def train_xgboost_model(X_train_scaled, y_train, X_test_scaled, y_test):

    xgb_classifier = xgb.XGBClassifier(random_state=42)
    xgb_classifier.fit(X_train_scaled, y_train)
    
    y_train_pred = xgb_classifier.predict(X_train_scaled)
    train_acc = accuracy_score(y_train, y_train_pred)
    print(f"Training Accuracy: {train_acc:.4f}")

    y_pred = xgb_classifier.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Validation Accuracy: {acc:.4f}")
    
    joblib.dump(xgb_classifier, "xgb_model.pkl")

    return xgb_classifier, train_acc, acc



