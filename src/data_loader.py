
import json


def save_students(students: list, file_path: str) -> None:
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def load_students(file_path: str) -> list:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("The JSON file is corrupted.")
