import pandas as pd


def sort_students(df: pd.DataFrame) -> pd.DataFrame:
    return df.sort_values(by="Python", ascending=False)


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    return df.rename(columns={
        "Python": "Python_Grade",
        "Math": "Math_Grade",
        "Databases": "Database_Grade"
    })


def remove_missing_students(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=["name"])


def fill_missing_grades(df: pd.DataFrame) -> pd.DataFrame:
    subjects = ["Python", "Math", "Databases"]
    df = df.copy()
    df[subjects] = df[subjects].fillna(df[subjects].mean())
    return df


def get_average_by_class(df: pd.DataFrame) -> pd.Series:
    return df.groupby("class")["Python"].mean()


def get_subject_statistics(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("class")[["Python", "Math"]].mean()