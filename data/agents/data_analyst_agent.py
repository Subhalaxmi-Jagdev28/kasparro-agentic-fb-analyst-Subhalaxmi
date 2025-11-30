import pandas as pd

def analyze_data(csv_path):
    df = pd.read_csv(csv_path)

    df["CTR"] = df["clicks"] / df["impressions"]
    df["CPA"] = df["spend"] / df["conversions"]
    df["ROAS"] = df["revenue"] / df["spend"]

    summary = {
        "avg_ctr": round(df["CTR"].mean(), 4),
        "avg_cpa": round(df["CPA"].mean(), 2),
        "avg_roas": round(df["ROAS"].mean(), 2),
        "best_ad": df.loc[df["ROAS"].idxmax()].to_dict(),
        "worst_ad": df.loc[df["ROAS"].idxmin()].to_dict()
    }

    return summary
