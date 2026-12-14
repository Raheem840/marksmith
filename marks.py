import numpy as np
#rows = students  columns = Maths, Programming, Networks
marks = np.array([
    [72, 85, 64],
    [45, 52, 38],
    [90, 78, 88],
    [55, 49, 61],
    [33, 67, 50],
])

print(marks.shape) # array shape (5,3)
print(np.mean(marks, axis=0)) # Each student's average
print(np.mean(marks, axis=1)) # Each subject's average
print(np.sum(marks<50))#Number of marks below 50

