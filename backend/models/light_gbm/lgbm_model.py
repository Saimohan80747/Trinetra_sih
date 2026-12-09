import lightgbm as lgb
import joblib
from sklearn.metrics import accuracy_score

def train_lightgbm_model(X_train_scaled, y_train, X_test_scaled, y_test):
    lgb_classifier = lgb.LGBMClassifier(random_state=42)
    lgb_classifier.fit(X_train_scaled, y_train)
    y_train_pred = lgb_classifier.predict(X_train_scaled)
    train_acc = accuracy_score(y_train, y_train_pred)
    print(f"LightGBM Training Accuracy: {train_acc:.4f}")
    y_pred = lgb_classifier.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"LightGBM Validation Accuracy: {acc:.4f}")
    joblib.dump(lgb_classifier, "lgbm_model.pkl")

    return lgb_classifier, train_acc, acc