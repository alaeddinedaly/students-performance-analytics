
import numpy as np
import pytest

from src.numpy_analysis import (
    get_student_averages,
    get_subject_averages,
    get_top_grade,
    get_passing_students,
)


@pytest.fixture
def grades():
    return np.array([
        [16, 14, 18],
        [18, 19, 15],
        [12, 15, 13]
    ])


def test_get_student_averages(grades):
    result = get_student_averages(grades)

    expected = np.array([16, 17.33333333, 13.33333333])

    np.testing.assert_allclose(result, expected)


def test_get_subject_averages(grades):
    result = get_subject_averages(grades)

    expected = np.array([15.33333333, 16, 15.33333333])

    np.testing.assert_allclose(result, expected)


def test_get_top_grade(grades):
    assert get_top_grade(grades) == 19.0


def test_get_passing_students(grades):
    assert get_passing_students(grades, 15) == 2


def test_all_students_pass():
    grades = np.array([
        [18, 19],
        [16, 17]
    ])

    assert get_passing_students(grades, 15) == 2


def test_no_students_pass():
    grades = np.array([
        [5, 8],
        [10, 12]
    ])

    assert get_passing_students(grades, 15) == 0


def test_student_exactly_at_passing_grade():
    grades = np.array([
        [14, 16]
    ])

    assert get_passing_students(grades, 15) == 1


def test_single_student_averages():
    grades = np.array([
        [10, 20, 15]
    ])

    np.testing.assert_allclose(
        get_student_averages(grades),
        np.array([15])
    )


def test_single_subject_averages():
    grades = np.array([
        [10],
        [20],
        [15]
    ])

    np.testing.assert_allclose(
        get_subject_averages(grades),
        np.array([15])
    )


def test_top_grade_with_negative_values():
    grades = np.array([
        [-10, -5],
        [-20, -2]
    ])

    assert get_top_grade(grades) == -2.0
