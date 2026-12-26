"""Task 01: Population Distribution Analysis (SYNTHETIC practice data)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save charts to files without opening windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Paths are built from this file's folder, so the script runs from anywhere
BASE = Path(__file__).resolve().parent
DATA = BASE / "dataset" / "population.csv"
OUT = BASE / "outputs"
AGE_LABELS = ["0-17", "18-30", "31-45", "46-60", "61+"]


def generate_data(rows=600):
    """Create a synthetic population dataset."""
    rng = np.random.default_rng(42)  # fixed seed = same data every time
    age = rng.normal(34, 17, rows).clip(1, 90).round().astype(int)
    df = pd.DataFrame({
        "Person_ID": range(1, rows + 1),
        "Age": age,
        "Gender": rng.choice(["Male", "Female", "Other"], rows, p=[0.50, 0.48, 0.02]),
        "City": rng.choice(["Hyderabad", "Mumbai", "Delhi", "Bengaluru", "Chennai"], rows),
    })
    df["Age_Group"] = pd.cut(df["Age"], bins=[0, 17, 30, 45, 60, 120], labels=AGE_LABELS)
    df.to_csv(DATA, index=False)


def load_data():
    """Generate the dataset if missing, then load and check it."""
    DATA.parent.mkdir(exist_ok=True)
    if not DATA.exists():
        generate_data()
    df = pd.read_csv(DATA)
    missing = {"Person_ID", "Age", "Gender", "City", "Age_Group"} - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")
    return df


def save_chart(filename, title, xlabel):
    plt.title(f"{title} (synthetic data)")
    plt.xlabel(xlabel)
    plt.ylabel("Number of people")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=150)
    plt.close()


def make_charts(df):
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    sns.histplot(df["Age"], bins=18, kde=True)  # continuous variable
    save_chart("age_histogram.png", "Age Distribution", "Age")

    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="Gender")  # categorical variable
    save_chart("gender_distribution.png", "Gender Distribution", "Gender")

    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="Age_Group", order=AGE_LABELS)
    save_chart("age_group_distribution.png", "Age Groups", "Age group")


def summarize(df):
    lines = [f"Total people: {len(df)}",
             f"Average age: {df['Age'].mean():.1f}",
             f"Median age: {df['Age'].median():.1f}"]
    for col in ["Gender", "Age_Group", "City"]:
        lines.append(f"\nCount by {col}:\n{df[col].value_counts().to_string()}")
    text = "\n".join(lines)
    print(text)
    (OUT / "summary.txt").write_text(text, encoding="utf-8")


def main():
    try:
        OUT.mkdir(exist_ok=True)
        df = load_data()
        summarize(df)
        make_charts(df)
        print(f"\nDone. Results saved in {OUT}")
    except (OSError, ValueError) as error:  # file and data problems
        raise SystemExit(f"Error: {error}")


if __name__ == "__main__":
    main()
