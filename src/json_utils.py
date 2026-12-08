
import json


def serialize_student(student: dict) -> str:
    return json.dumps(student, indent=4)


def deserialize_student(json_string: str) -> dict:
    try:
        return json.loads(json_string)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON string.")
