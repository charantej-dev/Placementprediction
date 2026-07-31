import os
import pandas as pd

# Your original absolute path — kept as the primary source.
DATA_PATH = r"C:\PlacementPrediction\data\placement_data.csv"

# Fallback used if DATA_PATH doesn't exist on this machine (e.g. when the
# project is opened somewhere other than the original Windows path).
FALLBACK_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "data",
    "placement_data.csv",
)


def load_data():
    path = DATA_PATH if os.path.exists(DATA_PATH) else FALLBACK_PATH
    df = pd.read_csv(path)
    return df


def get_summary(df):
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "target": "PlacementStatus",
        "missing_total": int(df.isnull().sum().sum()),
    }


def get_column_info(df):
    """One row per column: name, dtype, missing count."""
    info = []
    for col in df.columns:
        info.append({
            "name": col,
            "dtype": str(df[col].dtype),
            "missing": int(df[col].isnull().sum()),
        })
    return info


def get_preview(df, n=8):
    """First n rows as a list of dicts, in column order."""
    preview_df = df.head(n)
    return {
        "columns": list(preview_df.columns),
        "rows": preview_df.to_dict(orient="records"),
    }


def get_target_distribution(df, target_col="PlacementStatus"):
    """Counts for the target column, labelled for display."""
    counts = df[target_col].value_counts().to_dict()
    placed = int(counts.get(1, 0))
    not_placed = int(counts.get(0, 0))
    total = placed + not_placed
    return {
        "placed": placed,
        "not_placed": not_placed,
        "placed_pct": round(placed / total * 100, 1) if total else 0,
        "not_placed_pct": round(not_placed / total * 100, 1) if total else 0,
    }


if __name__ == "__main__":
    df = load_data()
    summary = get_summary(df)
    print(df.head())