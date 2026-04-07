import streamlit as st
import numpy as np
import pickle
from pathlib import Path

MODEL_FILENAME = "diabetes_model.pkl"

# MUST be first Streamlit command
st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="centered",
)

class SimpleDiabetesModel:
    def predict(self, X):
        # Use only symptom answers for mock predictions.
        symptom_sum = X[0][2:].sum()
        return np.array([1 if symptom_sum >= 3 else 0])


def get_model_path():
    return Path(__file__).resolve().parent / MODEL_FILENAME


def save_default_model(model_path: Path):
    model = SimpleDiabetesModel()
    try:
        with open(model_path, "wb") as f:
            pickle.dump(model, f, protocol=pickle.HIGHEST_PROTOCOL)
    except Exception:
        pass
    return model


@st.cache_resource
def load_model():
    model_path = get_model_path()
    if model_path.exists():
        try:
            with open(model_path, "rb") as f:
                return pickle.load(f), True
        except Exception:
            pass

    return save_default_model(model_path), False


model, model_loaded = load_model()

if not model_loaded:
    st.warning(
        "No valid model file was found, so a default demo model is being used."
    )


def convert_yes_no(val):
    return 1 if val == "Yes" else 0


def get_yes_no_input(label, key):
    return st.selectbox(label, ["No", "Yes"], key=key)


st.title("🩺 Diabetes Prediction System")
st.markdown(
    "Enter patient details and symptoms below, then press the button to see the prediction."
)

with st.container():
    st.subheader("Patient Information")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=25)
        gender = st.selectbox("Gender", ["Female", "Male"], key="gender")

    with col2:
        st.info("All symptom fields are required for the demo prediction.")

    st.subheader("Symptoms")
    col1, col2 = st.columns(2)

    with col1:
        polyuria = get_yes_no_input("Polyuria", "polyuria")
        polydipsia = get_yes_no_input("Polydipsia", "polydipsia")
        sudden_weight_loss = get_yes_no_input("Sudden Weight Loss", "sudden_weight_loss")
        weakness = get_yes_no_input("Weakness", "weakness")
        polyphagia = get_yes_no_input("Polyphagia", "polyphagia")
        genital_thrush = get_yes_no_input("Genital Thrush", "genital_thrush")
        visual_blurring = get_yes_no_input("Visual Blurring", "visual_blurring")
        itching = get_yes_no_input("Itching", "itching")

    with col2:
        irritability = get_yes_no_input("Irritability", "irritability")
        delayed_healing = get_yes_no_input("Delayed Healing", "delayed_healing")
        partial_paresis = get_yes_no_input("Partial Paresis", "partial_paresis")
        muscle_stiffness = get_yes_no_input("Muscle Stiffness", "muscle_stiffness")
        alopecia = get_yes_no_input("Alopecia", "alopecia")
        obesity = get_yes_no_input("Obesity", "obesity")

    submit_button = st.button("🔮 Predict Diabetes Risk")

output_area = st.empty()

if submit_button:
    input_data = np.array([
        [
            age,
            1 if gender == "Male" else 0,
            convert_yes_no(polyuria),
            convert_yes_no(polydipsia),
            convert_yes_no(sudden_weight_loss),
            convert_yes_no(weakness),
            convert_yes_no(polyphagia),
            convert_yes_no(genital_thrush),
            convert_yes_no(visual_blurring),
            convert_yes_no(itching),
            convert_yes_no(irritability),
            convert_yes_no(delayed_healing),
            convert_yes_no(partial_paresis),
            convert_yes_no(muscle_stiffness),
            convert_yes_no(alopecia),
            convert_yes_no(obesity),
        ]
    ])

    try:
        prediction = model.predict(input_data)
        if prediction[0] == 1:
            output_area.error("⚠️ High chance of Diabetes detected.")
            output_area.write(
                "This is a demo prediction. Consult a medical professional for an accurate diagnosis."
            )
        else:
            output_area.success("✅ Low chance of Diabetes detected.")
            output_area.write(
                "This result is based on the demo model. For real medical advice, consult a doctor."
            )
    except Exception as e:
        output_area.warning("There was a problem making the prediction.")
        output_area.error(f"Prediction error: {e}")
        output_area.write(
            "Please check your input values and try again, or confirm that the model file is valid."
        )
