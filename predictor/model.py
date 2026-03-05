"""
predictor/model.py
==================
Responsibilities
----------------
  1. Locate and load the pre-trained pickle model (slr_model.pkl) once
     at import time so we avoid disk I/O on every request.
  2. Expose a single public function  predict(years_experience)  that
     the Django view can call directly.

Usage in views.py
-----------------
  from .model import predict
  result = predict(5.5)   # returns predicted salary as a float
"""

import os
import pickle

# ------------------------------------------------------------------
# 1. Resolve the absolute path to the pickle file
#    This works regardless of the working directory Django is started
#    from, because we anchor to the location of this source file.
# ------------------------------------------------------------------
_BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
_MODEL_PATH = os.path.join(_BASE_DIR, "ml_model", "slr_model.pkl")

# ------------------------------------------------------------------
# 2. Load the model at module import time (eagerly on startup)
# ------------------------------------------------------------------
if not os.path.exists(_MODEL_PATH):
    raise FileNotFoundError(
        f"Trained model not found at '{_MODEL_PATH}'. "
        "Please run  python train_model.py  first."
    )

with open(_MODEL_PATH, "rb") as f:
    _model = pickle.load(f)


# ------------------------------------------------------------------
# 3. Public prediction function
# ------------------------------------------------------------------
def predict(years_experience: float) -> float:
    """
    Predict the salary for a given number of years of experience.

    Parameters
    ----------
    years_experience : float
        The number of years of professional experience (e.g. 3.5).

    Returns
    -------
    float
        The predicted annual salary (USD).

    Raises
    ------
    ValueError
        If years_experience is negative or unreasonably large.
    FileNotFoundError
        If the pickle model has not been generated yet.
    """
    # Basic input validation
    if years_experience < 0:
        raise ValueError("Years of experience cannot be negative.")
    if years_experience > 50:
        raise ValueError("Years of experience seems unrealistically large (> 50).")

    # sklearn expects a 2-D array: [[value]]
    prediction = _model.predict([[years_experience]])

    # prediction is a numpy array; return the scalar float
    return round(float(prediction[0]), 2)
