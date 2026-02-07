import pandas as pd
import matplotlib.pyplot as plt

from parser import load_wkt
from features import extract_features
from rules import rule_check
from ml_engine import train_model, predict
from decision import final_decision
from visualize import plot_base, highlight_error
from report import generate_report   # NEW

DATA_PATH = "../data/streets_xgen.wkt"

def main():
    geometries = load_wkt(DATA_PATH)
    records = []
    for g in geometries:
        records.append(extract_features(g))

    df = pd.DataFrame(records)
    FEATURE_COLS = ["min_seg", "mean_seg", "max_seg", "max_angle", "angle_var"]
    model = train_model(df, FEATURE_COLS)
    df = predict(model, df, FEATURE_COLS)
    plot_base(geometries)
    for i, row in df.iterrows():
        rule_reasons = rule_check(row)
        status, final_reasons = final_decision(rule_reasons, row["ml_flag"])

        if status != "OK":
            # Console report (QA output) 
            generate_report(i, status, final_reasons)

            # Visual highlight on the plot
            error_point = row["coords"][1]
            highlight_error(geometries[i], error_point)

    plt.title("GeoSentinel.AI — Automated Geometry QA")
    plt.show()


if __name__ == "__main__":
    main()
