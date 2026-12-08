"""Accuracy assessment from the confusion matrix.

Rows hold the reference (ground-truth) class and columns hold the class assigned
by the classifier.

Reads  data/confusion_matrix.csv
Writes results/accuracy_summary.csv  (per-class producer's / user's accuracy)
       results/accuracy_overall.csv  (overall accuracy and Kappa)
"""
import pandas as pd

from lulc_utils import RESULTS, load_confusion


def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    cm = load_confusion()
    classes = list(cm.index)
    n = cm.values.sum()
    diag = pd.Series({k: cm.loc[k, k] for k in classes})
    row_total = cm.sum(axis=1)          # reference points per class
    col_total = cm.sum(axis=0)          # points the classifier labelled as each class

    per_class = pd.DataFrame(
        {
            "reference_points": row_total,
            "classified_points": col_total,
            "correct": diag,
            "producers_accuracy_pct": diag / row_total * 100,
            "users_accuracy_pct": diag / col_total * 100,
        }
    ).round(1)
    per_class.index.name = "class"
    per_class.to_csv(RESULTS / "accuracy_summary.csv")

    overall = diag.sum() / n
    chance = (row_total * col_total).sum() / n**2
    kappa = (overall - chance) / (1 - chance)
    pd.DataFrame(
        {"metric": ["overall_accuracy_pct", "kappa", "reference_points"],
         "value": [round(overall * 100, 2), round(kappa, 3), int(n)]}
    ).to_csv(RESULTS / "accuracy_overall.csv", index=False)

    print(per_class.to_string(), "\n")
    print(f"Overall accuracy: {overall * 100:.2f}%   Kappa: {kappa:.3f}   N = {int(n)}")


if __name__ == "__main__":
    main()
