🩺 Diabetes Prediction System

A simple Streamlit web application that predicts the likelihood of diabetes based on patient details and symptoms.

🚀 Features
User-friendly interface built with Streamlit
Input patient details like age and gender
Select symptoms using dropdowns
Predict diabetes risk instantly
Uses a fallback demo model if no trained model is found
📁 Project Structure
.
├── app.py                  # Main Streamlit application
├── diabetes_model.pkl      # Saved model file (auto-generated if missing)
└── README.md               # Project documentation
⚙️ Installation
Clone the repository:
git clone https://github.com/your-username/diabetes-prediction.git
cd diabetes-prediction
Install dependencies:
pip install streamlit numpy
▶️ Running the App

Run the following command:

streamlit run app.py
🧠 Model Information
If a trained model (diabetes_model.pkl) is available, it will be loaded.
Otherwise, a default demo model is created and used.
The demo model predicts diabetes risk based on the number of symptoms selected.
🧾 Input Parameters
👤 Patient Information
Age
Gender
⚠️ Symptoms (Yes/No)
Polyuria
Polydipsia
Sudden Weight Loss
Weakness
Polyphagia
Genital Thrush
Visual Blurring
Itching
Irritability
Delayed Healing
Partial Paresis
Muscle Stiffness
Alopecia
Obesity
📊 Prediction Output
⚠️ High chance of Diabetes
✅ Low chance of Diabetes

⚠️ Disclaimer: This is a demo application and not a substitute for professional medical advice.

🛠️ Tech Stack
Python
Streamlit
NumPy
Pickle
