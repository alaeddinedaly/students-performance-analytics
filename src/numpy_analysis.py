import numpy as np


def get_student_averages(grades: np.ndarray) -> np.ndarray:
    return np.mean(grades, axis = 1)



def get_subject_averages(grades: np.ndarray) -> np.ndarray:
    return np.mean(grades, axis = 0)


def get_top_grade(grades: np.ndarray) -> float:
    return float(grades.max())


def get_passing_students(grades: np.ndarray, passing_grade: float) -> int:
    student_averages = get_student_averages(grades)
    passing_students = student_averages >= passing_grade
    return int(passing_students.sum())
         