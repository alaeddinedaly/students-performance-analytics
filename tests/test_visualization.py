import pytest
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from src.visualization import (
    plot_student_grades,
    plot_subject_averages,
    plot_grade_distribution,
    plot_pass_fail,
)


@pytest.fixture
def students_df():
    return pd.DataFrame({
        "name": ["Ali", "Sara", "Yassine"],
        "Python": [16, 18, 12],
        "Math": [14, 19, 15],
        "Databases": [18, 15, 13],
    })


@pytest.fixture(autouse=True)
def prevent_show(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)


def test_plot_student_grades(students_df):
    plot_student_grades(students_df)
    assert len(plt.gcf().axes) == 1
    plt.close("all")


def test_plot_subject_averages(students_df):
    plot_subject_averages(students_df)
    assert len(plt.gcf().axes) == 1
    plt.close("all")


def test_plot_grade_distribution(students_df):
    plot_grade_distribution(students_df)
    assert len(plt.gcf().axes) == 1
    plt.close("all")


def test_plot_pass_fail(students_df):
    plot_pass_fail(students_df, 15)
    assert len(plt.gcf().axes) == 1
    plt.close("all")
