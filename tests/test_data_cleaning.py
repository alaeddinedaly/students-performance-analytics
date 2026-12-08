
import pandas as pd
import pytest

from src.data_cleaning import (
    sort_students,
    rename_columns,
    remove_missing_students,
    fill_missing_grades,
    get_average_by_class,
    get_subject_statistics,
)


@pytest.fixture
def students():
    return pd.DataFrame({
        "name": ["Ali", "Sara", "Youssef", "Mona"],
        "class": ["A", "B", "A", "B"],
        "Python": [16, 18, 12, 20],
        "Math": [14, 19, 15, 17],
        "Databases": [18, 15, 13, 16]
    })


def test_sort_students(students):
    result = sort_students(students)

    assert result["Python"].tolist() == [20, 18, 16, 12]


def test_rename_columns(students):
    result = rename_columns(students)

    assert "Python_Grade" in result.columns
    assert "Math_Grade" in result.columns
    assert "Database_Grade" in result.columns


def test_remove_missing_students():
    df = pd.DataFrame({
        "name": ["Ali", None, "Sara"],
        "Python": [16, 12, 18]
    })

    result = remove_missing_students(df)

    assert len(result) == 2
    assert result["name"].isna().sum() == 0


def test_fill_missing_grades():
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "Youssef"],
        "Python": [10, None, 20],
        "Math": [12, 18, None],
        "Databases": [None, 14, 16]
    })

    result = fill_missing_grades(df)

    assert result.isna().sum().sum() == 0
    assert result.loc[1, "Python"] == pytest.approx(15)
    assert result.loc[2, "Math"] == pytest.approx(15)


def test_fill_missing_grades_does_not_modify_original():
    df = pd.DataFrame({
        "name": ["Ali", "Sara"],
        "Python": [10, None],
        "Math": [12, 18],
        "Databases": [14, 16]
    })

    fill_missing_grades(df)

    assert pd.isna(df.loc[1, "Python"])


def test_get_average_by_class(students):
    result = get_average_by_class(students)

    assert result["A"] == 14
    assert result["B"] == 19


def test_get_subject_statistics(students):
    result = get_subject_statistics(students)

    assert result.loc["A", "Python"] == 14
    assert result.loc["B", "Math"] == 18
