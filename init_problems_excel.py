import pandas as pd

FILE_PATH = "problems_tracker.xlsx"

columns = [
    "Date",
    "Platform",
    "Problem Name",
    "Problem Difficulty",
    "Topic",
    "Problem Link",
    "Status"
]

df = pd.DataFrame(columns=columns)
df.to_excel(FILE_PATH, index=False)

print("problems_tracker.xlsx initialized with headers")