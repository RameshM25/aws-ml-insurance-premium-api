import pickle
import pandas as pd
from config.city_tier import TIER_1_CITIES, TIER_2_CITIES

# Load the model package
try:
    with open("model/model.pkl", "rb") as file:
        model_package = pickle.load(file)

    regression_model = model_package["regression_model"]
    classification_model = model_package["classification_model"]
    model_info = model_package["model_info"]

except Exception as e:
    regression_model = None
    classification_model = None
    model_info = {}
    print(f"Error loading model: {e}")

def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    return round(weight_kg / ((height_cm / 100) ** 2), 2)

def get_age_group(age: int) -> str:
    if age < 25: return "young"
    if age < 45: return "middle_age"
    if age < 65: return "mature_age"
    return "senior"

def get_bmi_category(bmi: float) -> str:
    if bmi < 24: return "healthy"
    if bmi < 30: return "average_health"
    return "high_risk"

def get_lifestyle_risk(bmi: float, smoker: str) -> str:
    smoker = str(smoker).lower()
    if smoker == "yes" and bmi >= 30: return "high"
    if smoker == "yes" or bmi >= 30: return "medium"
    if 24 <= bmi < 30: return "medium"
    return "low"

def get_city_tier(city: str) -> str:
    city = str(city).strip().title()
    if city in TIER_1_CITIES: return "tier_1"
    if city in TIER_2_CITIES: return "tier_2"
    return "tier_3"

def normalize_occupation(occupation: str) -> str:
    return str(occupation).strip().lower().replace(" ", "_")

def create_model_input(data: dict):
    city = data["city"].strip().title()
    occupation = normalize_occupation(data["occupation"])

    bmi = calculate_bmi(data["weight"], data["height"])
    age_group = get_age_group(data["age"])
    bmi_category = get_bmi_category(bmi)
    lifestyle_risk = get_lifestyle_risk(bmi, data["smoker"])
    city_tier = get_city_tier(city)

    model_input = {
        "age": data["age"],
        "weight": data["weight"],
        "height": data["height"],
        "income_lpa": data["income_lpa"],
        "bmi": bmi,
        "smoker": data["smoker"],
        "city": city,
        "occupation": occupation,
        "age_group": age_group,
        "bmi_category": bmi_category,
        "lifestyle_risk": lifestyle_risk,
        "city_tier": city_tier,
    }

    calculated_features = {
        "bmi": bmi,
        "age_group": age_group,
        "bmi_category": bmi_category,
        "lifestyle_risk": lifestyle_risk,
        "city_tier": city_tier,
    }

    return pd.DataFrame([model_input]), calculated_features

def build_risk_reasons(data: dict, features: dict) -> list[str]:
    reasons = []
    if features["age_group"] == "senior": reasons.append("Senior age group increases premium risk.")
    elif features["age_group"] == "mature_age": reasons.append("Mature age group adds moderate premium risk.")

    if features["bmi_category"] == "high_risk": reasons.append("BMI is in high-risk range.")
    elif features["bmi_category"] == "average_health": reasons.append("BMI is in average-health range.")

    if data["smoker"] == "yes": reasons.append("Smoking status significantly increases risk.")
    if features["city_tier"] == "tier_1": reasons.append("Tier 1 city can increase estimated premium cost.")
    if data["income_lpa"] > 35: reasons.append("Higher income segment may be linked with higher coverage value.")

    if not reasons: reasons.append("Customer has a relatively low-risk profile.")
    return reasons
