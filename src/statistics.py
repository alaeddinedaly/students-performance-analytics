
from collections import Counter, defaultdict, deque


def count_grades(students: list) -> Counter:
    grades = []

    for student in students:
        grades.extend(student["grades"].values())

    return Counter(grades)


def group_students_by_age(students: list) -> defaultdict:
    grouped = defaultdict(list)

    for student in students:
        grouped[student["age"]].append(student["name"])

    return grouped


def get_recent_students(students: list, limit: int) -> deque:
    if limit < 0:
        raise ValueError("Limit cannot be negative.")

    return deque(students, maxlen=limit)
