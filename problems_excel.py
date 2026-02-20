import pandas as pd

FILE_PATH = "problems_tracker.xlsx"

def add_problem(data):
    df = pd.read_excel(FILE_PATH)

    new_row = {
        "Date": data["date"],
        "Platform": data["platform"],
        "Problem Name": data["problem_name"],
        "Problem Difficulty": data["problem_difficulty"],
        "Topic": data["topic"],
        "Problem Link": data["problem_link"],
        "Status": data["status"]
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(FILE_PATH, index=False)

    return "Problem added successfully"