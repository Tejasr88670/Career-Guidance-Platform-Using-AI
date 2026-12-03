import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
data = pd.read_csv("career_dataset.csv")

print("Dataset loaded successfully!")
print("Number of records:", len(data))

# 2. Select input features
features = [
    "programming",
    "mathematics",
    "communication",
    "ai_interest",
    "data_analysis",
    "creativity",
    "problem_solving"
]

X = data[features]

# 3. Select target
y = data["career"]

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Create ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 6. Train model
model.fit(X_train, y_train)

print("Model training completed!")

# 7. Test model
y_prediction = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    y_prediction
)

print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("\nDetailed Classification Report:")
print(classification_report(y_test, y_prediction))

# 8. Feature Importances
print("Feature Importances:")
for feat, imp in sorted(zip(features, model.feature_importances_), key=lambda x: x[1], reverse=True):
    print(f"  - {feat:16s}: {round(imp * 100, 2)}%")

# 9. Save model
with open("career_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\ncareer_model.pkl created and saved successfully!")
