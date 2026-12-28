from data import load_df, to_array, next_id,append_student, SUBJECTS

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
        
def ask_text(prompt):
    while True:
        text = input(prompt).strip().upper()
        if text:
            return text 
        print("This can't be empty")
        
def ask_yes_no(prompt):
    while True:
        answer = input("Y/N").strip().lower()
        if answer in ("y","n"):
            return answer == "y"
        print("Type 'y' or 'n'")               

def add_student_flow():
      # ask name, group, then 3 marks; reject a duplicate name
      df = load_df()
      name= ask_text("Enter name: ").title()
      same_name= df[df["name"].str.lower() == name.lower()]
      if not same_name.empty:
          print(f"Already exists on file with that name  : {same_name["id"].to_list()}")
          if not ask_yes_no("Is this a different student"):
              print("Cancelled")
              return
                        
      group=ask_text("Enter group: ")
      marks=[ask_mark(subject) for subject in SUBJECTS]
      student_id = next_id(df)
      append_student(student_id,name,group,marks)
      print(f"Added {student_id} {name} (group {group}): {marks}")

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