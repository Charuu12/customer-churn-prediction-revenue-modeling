import joblib
import pandas as pd

from pathlib import Path


# ---------------------------------
# Load Model Artifacts
# ---------------------------------

MODEL_PATH = Path(__file__).resolve().parent / "churn_artifacts.pkl"

artifacts = joblib.load(MODEL_PATH)

model = artifacts["model"]
scaler = artifacts["scaler"]

feature_columns = artifacts["feature_columns"]
numerical_columns = artifacts["numerical_columns"]
categorical_columns = artifacts["categorical_columns"]

threshold = artifacts["threshold"]

MODEL_VERSION = "1.0.0"


# ---------------------------------
# Feature Engineering
# ---------------------------------

def engineer_features(df):

    df["ComplaintRate"] = (
        df["SupportTicketsPerMonth"] / (df["AccountAge"] + 1)
    )

    df["RevenuePerMonth"] = (
        df["TotalCharges"] / (df["AccountAge"] + 1)
    )

    df["CLV"] = (
        df["MonthlyCharges"] * df["AccountAge"]
    )

    df["EngagementRatio"] = (
        df["ViewingHoursPerWeek"] / (df["AccountAge"] + 1)
    )

    df["DownloadIntensity"] = (
        df["ContentDownloadsPerMonth"] /
        (df["ViewingHoursPerWeek"] + 1)
    )

    df["SupportBurden"] = (
        df["SupportTicketsPerMonth"] /
        (df["ViewingHoursPerWeek"] + 1)
    )

    df["WatchlistUtilization"] = (
        df["WatchlistSize"] /
        (df["ViewingHoursPerWeek"] + 1)
    )

    df["RevenuePerViewingHour"] = (
        df["TotalCharges"] /
        (df["ViewingHoursPerWeek"] * df["AccountAge"] + 1)
    )

    return df


# ---------------------------------
# Preprocessing
# ---------------------------------

def preprocess_input(user_input: dict):

    df = pd.DataFrame([user_input])

    # Feature Engineering
    df = engineer_features(df)

    # One-Hot Encoding
    df = pd.get_dummies(
        df,
        columns=categorical_columns,
        drop_first=True
    )

    # Align columns with training data
    df = df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Apply saved scaler
    df[numerical_columns] = scaler.transform(
        df[numerical_columns]
    )

    return df


# ---------------------------------
# Risk Classification
# ---------------------------------

def classify_risk(probability):

    if probability <= 0.20:
        return "Low Risk"

    elif probability <= 0.40:
        return "Medium Risk"

    else:
        return "High Risk"


# ---------------------------------
# Prediction Function
# ---------------------------------

def predict_output(user_input: dict):

    # Preprocess customer data
    df = preprocess_input(user_input)

    # Predict churn probability
    probabilities = model.predict_proba(df)[0]

    # Find probability corresponding to churn class (1)
    churn_index = list(model.classes_).index(1)

    churn_probability = float(probabilities[churn_index])

    # Binary prediction using saved threshold
    prediction = int(churn_probability >= threshold)

    # Risk classification
    risk_level = classify_risk(churn_probability)

    # Revenue calculations
    monthly_charges = user_input["MonthlyCharges"]

    annual_revenue = monthly_charges * 12

    revenue_at_risk = churn_probability * monthly_charges

    return {

        "churn_probability": round(churn_probability * 100, 2),

        "churn_prediction": prediction,

        "churn_status": (
            "Likely to Churn"
            if prediction == 1
            else "Unlikely to Churn"
        ),

        "risk_level": risk_level,

        "monthly_charges": round(monthly_charges, 2),

        "annual_revenue": round(annual_revenue, 2),

        "expected_monthly_revenue_at_risk": round(
            revenue_at_risk, 2
        )

    }