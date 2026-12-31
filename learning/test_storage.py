from pathlib import Path
from tempfile import TemporaryDirectory

from task_model import create_task
from task_storage import save_tasks, load_tasks

with TemporaryDirectory() as folder:
    test_file = Path(folder) / "test_tasks.json"

    task = create_task("Study Python", "Programming")

    save_tasks([task],test_file)

    loaded = load_tasks(test_file)

    print(loaded)
    assert loaded == [task]

    print("Storage test passed!")

    missing_file = Path(folder) / "missing.json"

    assert load_tasks(missing_file) == []

    print("Missing file test passed!")