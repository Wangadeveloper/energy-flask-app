import pandas as pd
from catboost import CatBoostRegressor

def predict_from_filtered_data(user_inputs):
    df = pd.read_csv("sample_500.csv").head(500)

    # filter data
    filtered = df[
        (df["county"] == user_inputs["county"]) &
        (df["is_business"] == user_inputs["is_business"]) &
        (df["product_type"] == user_inputs["product_type"]) &
        (df["installed_capacity"] == user_inputs["installed_capacity"])
    ]

    if filtered.empty:
        return pd.DataFrame([{"message": "No matching records found for these inputs"}])

    model = CatBoostRegressor()
    model.load_model("catboost_model.cbm")

    X = filtered.drop(columns=["target"], errors="ignore")
    y_true = filtered["target"] if "target" in filtered.columns else None

    filtered["predicted_target"] = model.predict(X)

    # summarize results by hour if available
    if "hour" in filtered.columns and y_true is not None:
        hourly_summary = filtered.groupby("hour")[["target", "predicted_target"]].mean().reset_index()
        return hourly_summary
    else:
        return filtered[["hour", "predicted_target"]] if "hour" in filtered.columns else filtered
