from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.metrics import accuracy_score
def train_random_forest(X_train_scaled, y_train, X_test_scaled, y_test):
   
    rf_classifier = RandomForestClassifier(random_state=42)
    rf_classifier.fit(X_train_scaled, y_train)
    y_train_pred = rf_classifier.predict(X_train_scaled)
    train_acc = accuracy_score(y_train, y_train_pred)
    print(f"Random Forest Training Accuracy: {train_acc:.4f}")
    y_pred = rf_classifier.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Random Forest Validation Accuracy: {acc:.4f}")
    joblib.dump(rf_classifier, "rf_model.pkl")
    return rf_classifier,train_acc,acc