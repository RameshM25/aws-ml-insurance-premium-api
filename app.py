import streamlit as st
import requests
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Insurance Premium Predictor",
    page_icon="🛡️",
    layout="centered"
)

# --- HEADER ---
st.title("🛡️ Advanced Insurance Premium Intelligence")
st.markdown("""
Welcome to the internal portal for premium prediction. 
Adjust the customer metrics below to see the ML model's real-time risk assessment and premium calculation.
""")

# --- API ENDPOINT ---
# Points to 'backend' (the Docker Compose service name for your FastAPI container)
API_URL = os.getenv("API_URL", "http://backend:8000/predict")

# --- USER INPUT FORM ---
with st.form("customer_form"):
    st.subheader("Customer Profile")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.slider("Age", min_value=18, max_value=100, value=35)
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0)
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=150.0, value=75.0)
        
    with col2:
        income_lpa = st.number_input("Income (LPA)", min_value=0.0, max_value=200.0, value=12.5)
        smoker = st.selectbox("Smoking Status", ["no", "yes"])
        city = st.text_input("City", value="Mumbai")
        occupation = st.selectbox("Occupation", ["salaried", "self_employed", "business", "student", "other"])

    # Submit button
    submitted = st.form_submit_button("Calculate Premium & Risk")

# --- PROCESS PREDICTION ---
if submitted:
    # Build the payload matching your FastAPI CustomerInput schema
    payload = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        with st.spinner("Analyzing profile..."):
            # Call your FastAPI backend
            response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                
                st.divider()
                st.subheader("Prediction Results")
                
                # --- DISPLAY METRICS ---
                res_col1, res_col2, res_col3 = st.columns(3)
                
                with res_col1:
                    st.metric(label="Estimated Annual Premium", value=f"${data['estimated_annual_premium']:,.2f}")
                
                with res_col2:
                    # Color-code the risk category
                    cat = data['premium_category'].upper()
                    if cat == "LOW":
                        st.success(f"Risk: {cat}")
                    elif cat == "MEDIUM":
                        st.warning(f"Risk: {cat}")
                    else:
                        st.error(f"Risk: {cat}")
                        
                with res_col3:
                    st.metric(label="AI Confidence", value=f"{data['confidence_percent']}%")
                
                # --- DISPLAY RISK REASONS ---
                st.markdown("### Risk Factors Identified")
                if data['risk_reasons']:
                    for reason in data['risk_reasons']:
                        st.markdown(f"- ⚠️ {reason}")
                else:
                    st.markdown("- ✅ No significant risk factors identified.")
                    
                # Expandable section for raw ML calculated features
                with st.expander("View Internal Model Features (For Data Science Team)"):
                    st.json(data['calculated_features'])
                    st.write("Confidence Scores:", data['confidence_scores'])

            else:
                st.error(f"API Error: {response.text}")
                
    except requests.exceptions.ConnectionError:
        st.error("Failed to connect to the backend. Is your FastAPI server running?")