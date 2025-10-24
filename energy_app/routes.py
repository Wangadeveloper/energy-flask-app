from flask import Blueprint, render_template, request
from energy_app.forms import UserInputForm
from energy_app.prediction import predict_from_filtered_data
import pandas as pd

main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def home():
    df = pd.read_csv("sample_500.csv").head(500)
    form = UserInputForm()

    # Populate select fields dynamically
    form.county.choices = [(int(v), f"County {v}") for v in sorted(df["county"].unique()[:5])]
    form.is_business.choices = [(int(v), "Business" if v == 1 else "Non-Business") for v in sorted(df["is_business"].unique()[:2])]
    form.product_type.choices = [(int(v), f"Type {v}") for v in sorted(df["product_type"].unique()[:4])]
    form.installed_capacity.choices = [(float(v), f"{v:.2f} MW") for v in sorted(df["installed_capacity"].unique()[:5])]

    if request.method == "POST":
        print("=== FORM SUBMITTED ===")
        print("Form data received:", request.form.to_dict())

        if form.validate_on_submit():
            print("✅ Form validated successfully")
            user_inputs = {
                "county": form.county.data,
                "is_business": form.is_business.data,
                "product_type": form.product_type.data,
                "installed_capacity": form.installed_capacity.data
            }
            print("User inputs:", user_inputs)

            results_df = predict_from_filtered_data(user_inputs)
            return render_template(
                "dashboard.html",
                tables=[results_df.to_html(classes="table table-striped", index=False)],
                titles=results_df.columns.values
            )
        else:
            print("❌ Form validation failed")
            print("Errors:", form.errors)  # <-- this line logs all validation issues

    return render_template("home.html", form=form)
