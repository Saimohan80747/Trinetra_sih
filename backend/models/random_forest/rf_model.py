from sklearn.ensemble import RandomForestClassifier
import joblib
def train_random_forest(X_train_scaled, y_train):
   
    rf_classifier = RandomForestClassifier(random_state=42)
    rf_classifier.fit(X_train_scaled, y_train)
    joblib.dump(rf_classifier, "rf_model.pkl")
    return rf_classifier
