
import pandas as pd
import numpy as np

from src.data_loader import load_students, save_students
from src.statistics import (
    count_grades,
    group_students_by_age,
    get_recent_students
)
from src.numpy_analysis import (
    get_student_averages,
    get_subject_averages,
    get_top_grade,
    get_passing_students
)
from src.pandas_analysis import (
    get_passing_students as get_passing_students_df,
    get_average_grade,
    get_top_student
)
from src.visualization import (
    plot_student_grades,
    plot_subject_averages,
    plot_grade_distribution,
    plot_pass_fail
)


DATA_PATH = "data/students.json"
GRADES_PATH = "data/grades.csv"


def main():
    students = load_students(DATA_PATH)

    if not students:
        print("No student data found.")
        return

    while True:
        print("\n===== STUDENT PERFORMANCE ANALYTICS =====")
        print("1. Display students")
        print("2. Display grade statistics")
        print("3. Analyze grades with NumPy")
        print("4. Analyze grades with Pandas")
        print("5. Display visualizations")
        print("6. Save student data")
        print("0. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            for student in students:
                print(
                    student["name"],
                    student["age"],
                    student["grades"]
                )

        elif choice == "2":
            print("Grade counts:", count_grades(students))
            print("Students grouped by age:",
                  dict(group_students_by_age(students)))
            print("Recent students:",
                  list(get_recent_students(students, 3)))

        elif choice == "3":
            grades = np.array([
                list(student["grades"].values())
                for student in students
            ])

            print("Student averages:", get_student_averages(grades))
            print("Subject averages:", get_subject_averages(grades))
            print("Highest grade:", get_top_grade(grades))
            print("Passing students:",
                  get_passing_students(grades, 10))

        elif choice == "4":
            df = pd.read_csv(GRADES_PATH)

            print("Overall average:", get_average_grade(df))
            print("Top student:", get_top_student(df))
            print("Passing students:")
            print(get_passing_students_df(df, 10))

        elif choice == "5":
            df = pd.read_csv(GRADES_PATH)

            plot_student_grades(df)
            plot_subject_averages(df)
            plot_grade_distribution(df)
            plot_pass_fail(df, 10)

        elif choice == "6":
            save_students(students, DATA_PATH)
            print("Student data saved.")

        elif choice == "0":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
