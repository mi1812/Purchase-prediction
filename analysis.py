import pandas as pd

data = pd.read_csv("data.csv")

print("Average Salary:", data["Salary"].mean())
print("People who bought:", data["Bought"].sum())