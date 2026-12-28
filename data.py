import csv
import pandas as pd

CSV_PATH = "marks.csv"
SUBJECTS = ["maths", "programming", "networks"]

def load_df(path=CSV_PATH):
    return pd.read_csv(path)

def to_array(df):
    return df[SUBJECTS].to_numpy()

def next_id(df):
    if df.empty:
        return "S01"
    highest=df['id'].str[1:].astype(int).max()
    return f'S{highest +1:02d}'

def ends_with_newline(path):
    with open(path, "r") as f:
        text = f.read()
    return text == "" or text.endswith("\n")


def append_student(student_id,name, group, marks, path=CSV_PATH):
    needs_newline = not ends_with_newline(path)
    with open(path, "a", newline="") as f:
        if needs_newline:
            f.write("\n")
        csv.writer(f, lineterminator="\n").writerow([student_id,name, group, *marks])
        
        
if __name__ == "__main__":
    import shutil
    shutil.copy(CSV_PATH, "test_marks.csv")
    test_df = load_df("test_marks.csv")
    append_student(next_id(test_df), "Test Student", "B", [60, 70, 80],
                   path="test_marks.csv")
    test_df = load_df("test_marks.csv")
    print(test_df.tail(2))
    print(to_array(test_df).shape)        # expect (6, 3)