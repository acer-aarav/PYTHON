import os
import csv
import pandas as pd

def load_data(file_path="details.csv"):
    
    if not os.path.isabs(file_path) and not os.path.exists(file_path):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, os.path.basename(file_path))

    try:
        df = pd.read_csv(file_path)
        df = df.dropna()
        return df
    except (FileNotFoundError, pd.errors.EmptyDataError) as error:
        print(f"Unable to load data: {error}")
        return None


def findstudent(df, Roll_No):
    result = df[df["Roll_No"] == Roll_No]
    if result.empty:
        print("Student not found!")
        return None

    return result.iloc[0]


def addstudent(file_path, Roll_No, Name, Maths, Physics, comp, Attendance):
    
    if not os.path.isabs(file_path) and not os.path.exists(file_path):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, os.path.basename(file_path))

    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([Roll_No, Name, Maths, Physics, comp, Attendance])
    print(f"{Name} successfully add ho gaya!")
    
