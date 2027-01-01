from datetime import date

PRIORITY_SCORE = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

def get_deadline(task):
    due = task.get("due", "")

    if not due:
        return date.max

    return date.fromisoformat(due)

def sort_tasks(tasks):
    return sorted(
        tasks,
        key = lambda task: (
            task["status"] == "Completed",
            get_deadline(task),
            PRIORITY_SCORE[task["priority"]]
        )
    )

def get_overdue_tasks(tasks, today=None):
    if today is None:
        today = date.today()

    return [
        task for task in tasks
        if task["status"] != "Completed"
        and task.get("due")
        and get_deadline(task) < today
    ]

def get_high_priority_tasks(tasks):
    return [
        task for task in tasks
        if task["priority"] == "High"
        and task["status"] != "Completed"
    ]