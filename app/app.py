from flask import Flask, render_template
from src.data.load_data import (
    load_data,
    get_summary,
    get_column_info,
    get_preview,
    get_target_distribution,
)

app = Flask(__name__)

# Stub copy for pipeline stages that don't have real content/logic yet.
# Replace each description once that stage is built out.
SECTIONS = {
    "eda": {
        "step_no": "02",
        "page_title": "EDA",
        "description": (
            "Exploratory charts and summary statistics will live here once "
            "the dataset stage is connected."
        ),
    },
    "preprocessing": {
        "step_no": "03",
        "page_title": "Preprocessing",
        "description": (
            "Cleaning, encoding, and scaling steps will be documented and "
            "run from this page."
        ),
    },
    "models": {
        "step_no": "04",
        "page_title": "Models",
        "description": (
            "The trained models will be listed here, with links into their "
            "individual evaluation results."
        ),
    },
    "evaluation": {
        "step_no": "05",
        "page_title": "Evaluation",
        "description": (
            "Accuracy, precision, recall, and confusion matrices for each "
            "model will be shown here."
        ),
    },
    "comparison": {
        "step_no": "06",
        "page_title": "Comparison",
        "description": (
            "A side-by-side ranking of every model, with the reasoning "
            "behind the final pick."
        ),
    },
    "prediction": {
        "step_no": "07",
        "page_title": "Prediction",
        "description": (
            "A form for entering a student profile and getting a live "
            "placement prediction from the chosen model."
        ),
    },
}


@app.route("/")
def home():
    return render_template("home.html", active="home")


@app.route("/dataset")
def dataset():
    df = load_data()
    summary = get_summary(df)
    columns = get_column_info(df)
    preview = get_preview(df, n=8)
    target_dist = get_target_distribution(df, target_col=summary["target"])

    return render_template(
        "dataset.html",
        active="dataset",
        summary=summary,
        columns=columns,
        preview=preview,
        target_dist=target_dist,
    )


def _make_section_route(slug):
    def _view():
        data = SECTIONS[slug]
        return render_template("section.html", active=slug, **data)
    _view.__name__ = f"section_{slug}"
    return _view


for slug in SECTIONS:
    app.add_url_rule(f"/{slug}", endpoint=f"section_{slug}", view_func=_make_section_route(slug))


if __name__ == "__main__":
    app.run(debug=True)