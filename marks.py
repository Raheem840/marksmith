import numpy as np

SUBJECTS = ["Maths", "Programming", "Networks"]

# rows = students, columns = Maths, Programming, Networks
marks = np.array([
    [72, 85, 64],
    [45, 52, 38],
    [90, 78, 88],
    [55, 49, 61],
    [33, 67, 50],
])


def subject(marks, i):
    """Return column i (0 = Maths, 1 = Programming, 2 = Networks)."""
    return marks[:, i]


def student_averages(marks):
    """One average per student (collapses the subject columns)."""
    return np.mean(marks, axis=1)


def subject_averages(marks):
    """One average per subject (collapses the student rows)."""
    return np.mean(marks, axis=0)


def best_student(marks):
    """Position of the student with the highest average."""
    return int(np.argmax(student_averages(marks)))


def hardest_subject(marks):
    """Position of the subject with the lowest average."""
    return int(np.argmin(subject_averages(marks)))


def filter_students(marks, max_maths, min_programming):
    """Rows where Maths < max_maths AND Programming > min_programming."""
    mask = (subject(marks, 0) < max_maths) & (subject(marks, 1) > min_programming)
    return marks[mask]


def run_checks():
    assert list(subject(marks, 1)) == [85, 52, 78, 49, 67]
    assert best_student(marks) == 2
    assert hardest_subject(marks) == 0
    assert len(filter_students(marks, 80, 60)) == 2


if __name__ == "__main__":
    run_checks()
    print("shape:", marks.shape)
    print("subject averages:", subject_averages(marks))
    print("student averages:", student_averages(marks))
    print("marks below 50:", np.sum(marks < 50))
    print("best student: S0" + str(best_student(marks) + 1))
    print("hardest subject:", SUBJECTS[hardest_subject(marks)])
    print("highest mark:", np.max(marks))
    print("filtered students:\n", filter_students(marks, 80, 60))