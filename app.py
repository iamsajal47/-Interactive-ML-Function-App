import streamlit as st

# ---------------------------
# Streamlit Page Config
# ---------------------------
st.set_page_config(
    page_title="Interactive ML App",
    layout="centered",
    page_icon="🤖"
)

st.title("🤖 Interactive ML / Function App")
st.write("Use the inputs below to interact with your model or functions.")

# ---------------------------
# User Inputs
# ---------------------------

# 1️⃣ Numeric inputs (like sliders or number inputs)
st.header("Numeric Inputs")
num_input_1 = st.number_input("Enter first number", min_value=0.0, max_value=100.0, value=10.0, step=0.1)
num_input_2 = st.slider("Select a value (slider)", min_value=0, max_value=50, value=5)

# 2️⃣ Dropdowns (select one option)
st.header("Choose Options")
model_choice = st.selectbox(
    "Choose your model",
    ["Linear Regression", "Random Forest", "XGBoost"]
)

preprocessing_choice = st.selectbox(
    "Preprocessing option",
    ["None", "Standard Scaling", "MinMax Scaling"]
)

# 3️⃣ Checkboxes (toggle features)
st.header("Additional Options")
use_feature_1 = st.checkbox("Use Feature 1")
use_feature_2 = st.checkbox("Use Feature 2")
enable_logging = st.checkbox("Enable Logging", value=True)

# ---------------------------
# Button to trigger prediction / function
# ---------------------------
if st.button("Run Function / Predict"):
    # ---------------------------
    # Here you call your actual function/model
    # For example:
    # result = predict_model(num_input_1, num_input_2, model_choice, preprocessing_choice, ...)
    # ---------------------------
    
    # Dummy example calculation
    result = num_input_1 * num_input_2
    if use_feature_1:
        result += 10
    if use_feature_2:
        result += 5
    if model_choice == "Random Forest":
        result *= 1.1
    elif model_choice == "XGBoost":
        result *= 1.2

    st.success(f"✅ Your Result: {result}")

# ---------------------------
# Extra info / sidebar
# ---------------------------
st.sidebar.title("Settings / Info")
st.sidebar.info(
    """
    - Adjust sliders and inputs to change parameters.
    - Select model and preprocessing options.
    - Use checkboxes to enable additional features.
    """
)
