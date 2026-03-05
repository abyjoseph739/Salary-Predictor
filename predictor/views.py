"""
predictor/views.py
==================
Handles the main page of the SLR Prediction System.

GET  /   → renders the empty prediction form
POST /   → reads the X value, calls model.predict(), renders the result

All error scenarios are caught and returned to the template as a
human-readable error_message string.
"""

from django.shortcuts import render
from .model import predict


def index(request):
    """
    Main view for the Simple Linear Regression Prediction System.

    Context variables passed to the template
    -----------------------------------------
    prediction  : float | None  –  predicted salary (set on successful POST)
    years       : str   | None  –  the X value the user submitted (echo back)
    error       : str   | None  –  human-readable error description
    """

    # Default context (shown on initial GET request)
    context = {
        "prediction": None,
        "years": None,
        "error": None,
    }

    if request.method == "POST":

        # -------------------------------------------------------
        # 1. Read raw form input
        # -------------------------------------------------------
        raw_years = request.POST.get("years_experience", "").strip()

        # -------------------------------------------------------
        # 2. Validate: field must not be empty
        # -------------------------------------------------------
        if not raw_years:
            context["error"] = "Please enter the number of years of experience."
            return render(request, "predictor/index.html", context)

        # -------------------------------------------------------
        # 3. Validate: must be a valid number
        # -------------------------------------------------------
        try:
            years_experience = float(raw_years)
        except ValueError:
            context["error"] = (
                f"'{raw_years}' is not a valid number. "
                "Please enter a numeric value (e.g. 3.5)."
            )
            context["years"] = raw_years
            return render(request, "predictor/index.html", context)

        # -------------------------------------------------------
        # 4. Call the ML model
        # -------------------------------------------------------
        try:
            predicted_salary = predict(years_experience)
            context["prediction"] = f"{predicted_salary:,.2f}"   # e.g. "78,432.50"
            context["years"] = raw_years
        except (ValueError, FileNotFoundError) as exc:
            # Catches domain validation errors from model.py
            context["error"] = str(exc)
            context["years"] = raw_years

    return render(request, "predictor/index.html", context)
