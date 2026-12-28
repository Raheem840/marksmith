from data import load_df, to_array, append_student, SUBJECTS

def ask_mark(subject):
    while True:
        text = input(f"{subject} mark (0-100): ").strip()
        try:
            mark = int(text)
        except ValueError:
            print("Enter a whole number")
            continue
        if 0 <= mark <= 100:
            return mark
        print("Mark should be between 0 and 100")

def add_student_flow():
    ...   # ask name, group, then 3 marks; reject a duplicate name

def main():
    while True:
        print("\n1) Add student  2) NumPy analysis  3) Pandas report  4) Quit")
        choice = input("> ").strip()
        if choice == "1":
            add_student_flow()
        elif choice == "2":
            ...   # load, to_array, print your analysis functions
        elif choice == "3":
            ...   # load and show the report
        elif choice == "4":
            break
        else:
            print("Pick 1-4")

if __name__ == "__main__":
    main()