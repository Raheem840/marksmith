import numpy as np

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

print("shape:", marks.shape)
print("subject averages:", np.mean(marks, axis=0))
print("student averages:", np.mean(marks, axis=1))
print("programming marks:", subject(marks, 1))
print("marks below 50:", np.sum(marks < 50))

assert list(subject(marks, 1)) == [85, 52, 78, 49, 67]
print("subject() works")