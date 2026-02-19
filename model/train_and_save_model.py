import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("data/student_performance.csv")

# Features and target
X = df.drop("final_score", axis=1)
y = df["final_score"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "student_performance_model.pkl")

print("Model saved successfully!")
