import pandas as pd

df = pd.read_csv('marks.csv')

print(df)

subjects = ["maths", "programming", "networks"]

# subject averages
print(df[subjects].mean())

# student averages
df["average"] = df[subjects].mean(axis=1)
print(df)

# students averaging below 50
print(df[df["average"] < 50])

# best to worst
print(df.sort_values("average", ascending=False))