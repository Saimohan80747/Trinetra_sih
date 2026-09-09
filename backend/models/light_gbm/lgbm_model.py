import lightgbm as lgb
import joblib

def train_lightgbm_model(X_train_scaled, y_train, X_test_scaled, y_test):
    lgb_classifier = lgb.LGBMClassifier(random_state=42)
    lgb_classifier.fit(X_train_scaled, y_train)

    joblib.dump(lgb_classifier, "lgbm_model.pkl")

    return lgb_classifier