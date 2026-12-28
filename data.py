import csv
import pandas as pd

CSV_PATH = "marks.csv"
SUBJECTS = ["maths", "programming", "networks"]

def load_df(path=CSV_PATH):
    return pd.read_csv(path)

def to_array(df):
    return df[SUBJECTS].to_numpy()

def ends_with_newline(path):
    with open(path, "r") as f:
        text = f.read()
    return text == "" or text.endswith("\n")


def append_student(name, group, marks, path=CSV_PATH):
    needs_newline = not ends_with_newline(path)
    with open(path, "a", newline="") as f:
        if needs_newline:
            f.write("\n")
        csv.writer(f, lineterminator="\n").writerow([name, group, *marks])
        
        
if __name__ == "__main__":
    import shutil
    shutil.copy("marks.csv", "test_marks.csv")
    append_student("S06", "B", [60, 70, 80], path="test_marks.csv")
    test_df = load_df("test_marks.csv")
    print(test_df.tail(2))
    print(to_array(test_df).shape)