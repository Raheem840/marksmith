import pandas as pd

SUBJECTS = ["maths", "programming", "networks"]
GRADE_BINS = [0, 50, 60, 70, 80, 101]
GRADE_LABELS = ["F", "D", "C", "B", "A"]


def load_marks(path="marks.csv"):
    """Read the CSV and add average and grade columns."""
    df = pd.read_csv(path)
    df["average"] = df[SUBJECTS].mean(axis=1)
    df["grade"] = pd.cut(df["average"], bins=GRADE_BINS,
                         labels=GRADE_LABELS, right=False)
    return df


def main():
    df = load_marks()

    print("=== All students ===")
    print(df)

    print("\n=== Subject averages ===")
    print(df[SUBJECTS].mean())

    print("\n=== Averaging below 50 ===")
    print(df[df["average"] < 50])

    print("\n=== Ranking (best first) ===")
    print(df.sort_values("average", ascending=False))

    print("\n=== Students per grade ===")
    print(df.groupby("grade", observed=False)["name"].count())

    print("\n=== Subject averages per group ===")
    print(df.groupby("group")[SUBJECTS].mean())


if __name__ == "__main__":
    main()