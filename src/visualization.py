
import matplotlib.pyplot as plt
import pandas as pd


def plot_student_grades(df: pd.DataFrame) -> None:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)

    plt.bar(df["name"], averages)
    plt.xlabel("Students")
    plt.ylabel("Average Grade")
    plt.title("Student Average Grades")
    plt.show()


def plot_subject_averages(df: pd.DataFrame) -> None:
    averages = df[["Python", "Math", "Databases"]].mean()

    plt.bar(averages.index, averages.values)
    plt.xlabel("Subjects")
    plt.ylabel("Average Grade")
    plt.title("Subject Average Grades")
    plt.show()


def plot_grade_distribution(df: pd.DataFrame) -> None:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)

    plt.hist(averages, bins=5)
    plt.xlabel("Average Grade")
    plt.ylabel("Number of Students")
    plt.title("Grade Distribution")
    plt.show()


def plot_pass_fail(df: pd.DataFrame, passing_grade: float) -> None:
    averages = df[["Python", "Math", "Databases"]].mean(axis=1)

    passed = (averages >= passing_grade).sum()
    failed = (averages < passing_grade).sum()

    plt.pie(
        [passed, failed],
        labels=["Passed", "Failed"],
        autopct="%1.1f%%"
    )
    plt.title("Pass / Fail Distribution")
    plt.show()
