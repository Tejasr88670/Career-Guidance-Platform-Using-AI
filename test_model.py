import pickle
import numpy as np
import pandas as pd

# Load trained model
with open("career_model.pkl", "rb") as file:
    model = pickle.load(file)

feature_names = [
    "programming",
    "mathematics",
    "communication",
    "ai_interest",
    "data_analysis",
    "creativity",
    "problem_solving"
]

# Example student assessment input
student_data = pd.DataFrame([[
    5,  # Programming
    5,  # Mathematics
    3,  # Communication
    5,  # AI Interest
    5,  # Data Analysis
    2,  # Creativity
    5   # Problem Solving
]], columns=feature_names)

# Predict career and match probability
career = model.predict(student_data)[0]
probs = model.predict_proba(student_data)[0]
top_prob = round(float(np.max(probs)) * 100, 2)

print()
print("==============================")
print("   CAREER AI PREDICTION")
print("==============================")
print(f"Recommended Career: {career}")
print(f"Model Match Score : {top_prob}%")
print("==============================")
print()
