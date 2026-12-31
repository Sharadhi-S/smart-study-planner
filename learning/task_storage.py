import json
from pathlib import Path
from tempfile import NamedTemporaryFile

DATA_FILE = Path(__file__).parent / "study_tasks.json"


def save_tasks(tasks, path=DATA_FILE):
    if not isinstance(tasks, list):
        raise ValueError("Tasks must be a list")

    temp_path = None

    try:
        with NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            delete=False
        ) as temp:
            temp_path = Path(temp.name)
            json.dump(tasks, temp, indent=4)

        temp_path.replace(path)

    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

def load_tasks(path=DATA_FILE):
    if not path.exists():
        return[]

    with path.open("r", encoding="utf-8") as file:
        tasks = json.load(file)

    if not isinstance(tasks, list):
        raise ValueError("Invalid tasks data")

    return tasks