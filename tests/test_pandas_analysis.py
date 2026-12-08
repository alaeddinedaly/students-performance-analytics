
import pandas as pd
import pytest

from src.pandas_analysis import (
    load_grades,
    get_passing_students,
    get_average_grade,
    get_subject_average,
    get_top_student,
)


@pytest.fixture
def students():
    return pd.DataFrame({
        "name": ["Ali", "Sara", "Youssef"],
        "Python": [16, 18, 12],
        "Math": [14, 19, 15],
        "Databases": [18, 15, 13]
    })


def test_load_grades(tmp_path):
    file_path = tmp_path / "grades.csv"

    pd.DataFrame({
        "name": ["Ali"],
        "Python": [16],
        "Math": [14],
        "Databases": [18]
    }).to_csv(file_path, index=False)

    result = load_grades(str(file_path))

    assert len(result) == 1
    assert result.loc[0, "name"] == "Ali"


def test_get_passing_students(students):
    result = get_passing_students(students, 15)

    assert result["name"].tolist() == ["Ali", "Sara"]


def test_get_passing_students_none_pass(students):
    result = get_passing_students(students, 20)

    assert result.empty


def test_get_passing_students_all_pass(students):
    result = get_passing_students(students, 10)

    assert len(result) == 3


def test_get_average_grade(students):
    assert get_average_grade(students) == pytest.approx(15.5555555556)


def test_get_subject_average(students):
    assert get_subject_average(students, "Python") == pytest.approx(46 / 3)


def test_get_top_student(students):
    assert get_top_student(students) == "Sara"


def test_get_top_student_tie():
    df = pd.DataFrame({
        "name": ["Ali", "Sara"],
        "Python": [18, 16],
        "Math": [16, 18],
        "Databases": [17, 17]
    })

    # First occurrence wins when averages are tied.
    assert get_top_student(df) == "Ali"
