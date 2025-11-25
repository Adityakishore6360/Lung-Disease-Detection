# utils/disease_info.py
def get_disease_info(disease):
    database = {
        "Cancer": {
            "description": "Cancer is the uncontrolled growth of abnormal cells.",
            "future_symptoms": "Chest pain, weight loss, coughing blood",
            "doctors": ["Dr. A (Oncologist)", "Dr. B (AIIMS Delhi)"]
        },
        "Covid19": {
            "description": "COVID-19 is a viral respiratory illness.",
            "future_symptoms": "Fever, breathlessness, fatigue",
            "doctors": ["Dr. Verma (Pulmonologist)", "Dr. Shetty (KMC)"]
        },
        "Normal": {
            "description": "No disease detected. Stay healthy!",
            "future_symptoms": "N/A",
            "doctors": []
        },
        "Pneumonia": {
            "description": "Pneumonia causes inflammation in the lungs.",
            "future_symptoms": "Cough, fever, chills",
            "doctors": ["Dr. Patil (Chest Specialist)", "Dr. Rao (Manipal)"]
        },
        "Tuberculosis": {
            "description": "Tuberculosis is a serious infectious disease.",
            "future_symptoms": "Persistent cough, night sweats, fever",
            "doctors": ["Dr. Mehta (TB Center)", "Dr. Shah (NIMHANS)"]
        }
    }
    return database.get(disease, {})
