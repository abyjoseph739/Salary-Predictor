"""
train_model.py
==============
Purpose : Load the salary.csv dataset, train a Simple Linear Regression
          model, and save the trained model to a pickle file so that the
          Django application can reuse it without retraining.

Dataset columns
---------------
  YearsExperience  –  independent variable  (X)
  Salary           –  dependent variable    (Y)

Run this script ONCE from the project root:
  python train_model.py
"""

import os
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# ------------------------------------------------------------------
# 1. Paths
# ------------------------------------------------------------------
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
CSV_PATH   = os.path.join(BASE_DIR, "salary.csv")           # dataset
MODEL_DIR  = os.path.join(BASE_DIR, "predictor", "ml_model")
MODEL_PATH = os.path.join(MODEL_DIR, "slr_model.pkl")       # output

# ------------------------------------------------------------------
# 2. Load dataset
# ------------------------------------------------------------------
print(f"[INFO] Loading dataset from: {CSV_PATH}")
df = pd.read_csv(CSV_PATH)

print(f"[INFO] Dataset shape: {df.shape}")
print(df.head())

# ------------------------------------------------------------------
# 3. Prepare feature matrix X and target vector y
# ------------------------------------------------------------------
X = df[["YearsExperience"]]   # 2-D array required by sklearn
y = df["Salary"]

# ------------------------------------------------------------------
# 4. Train/test split (80 % train, 20 % test)
# ------------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ------------------------------------------------------------------
# 5. Train Simple Linear Regression model
# ------------------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

r2_score = model.score(X_test, y_test)
print(f"[INFO] Model R² score on test set: {r2_score:.4f}")
print(f"[INFO] Coefficient (slope)       : {model.coef_[0]:.4f}")
print(f"[INFO] Intercept                 : {model.intercept_:.4f}")

# ------------------------------------------------------------------
# 6. Save model using pickle
# ------------------------------------------------------------------
os.makedirs(MODEL_DIR, exist_ok=True)
with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)

print(f"[SUCCESS] Model saved to: {MODEL_PATH}")
