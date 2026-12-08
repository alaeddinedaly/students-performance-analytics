import pandas as pd


def load_grades(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)


def get_passing_students(df: pd.DataFrame, passing_grade: float) -> pd.DataFrame:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)
    return df[averages >= passing_grade]


def get_average_grade(df: pd.DataFrame) -> float:
    return float(df[["Python", "Math", "Databases"]].mean().mean())


def get_subject_average(df: pd.DataFrame, subject: str) -> float:
    return float(df[subject].mean())


def get_top_student(df: pd.DataFrame) -> str:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)
    return df.loc[averages.idxmax(), "name"]


def get_top_students(df: pd.DataFrame, passing_grade: float) -> pd.DataFrame:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)

    results = averages >= passing_grade

    df = df.copy()
    df["Average"] = averages

    return df.loc[results].sort_values(
        by="Average",
        ascending=False
    )

from collections import Counter


def get_grade_statistics(students: list) -> dict:
    grades = []

    for student in students:
        grades.extend(student["grades"].values())

    return {
        "total_grades": len(grades),
        "highest_grade": max(grades) if grades else None,
        "grade_counts": Counter(grades)
    }