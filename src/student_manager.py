
def create_student(student_id: int, name: str, age: int) -> dict:
    return {
        "id": student_id,
        "name": name,
        "age": age,
        "grades": {}
    }


def add_grade(student: dict, subject: str, grade: float) -> None:
    if isinstance(grade, bool) or not isinstance(grade, (int, float)):
        raise TypeError("Grade must be numeric.")

    if not 0 <= grade <= 20:
        raise ValueError("Grade must be between 0 and 20.")

    student["grades"][subject] = grade


def calculate_average(student: dict) -> float:
    grades = student["grades"]

    if not grades:
        return 0.0

    return sum(grades.values()) / len(grades)
