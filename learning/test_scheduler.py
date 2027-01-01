from datetime import date

from task_model import create_task
from task_scheduler import sort_tasks, get_overdue_tasks, get_high_priority_tasks


tasks = [
    create_task(
        "Read notes", "Physics",
        priority="Low", due="2027-01-10"
    ),
    create_task(
        "Finish assignment", "Maths",
        priority="High", due="2027-01-05"
    ),
    create_task(
        "Practice Python", "Programming",
        priority="Medium", due="2027-01-05"
    )
]

sorted_tasks = sort_tasks(tasks)

for task in sorted_tasks:
    print(task["title"], "-", task["priority"])

assert sorted_tasks[0]["title"] == "Finish assignment"
assert sorted_tasks[1]["title"] == "Practice Python"

overdue = get_overdue_tasks(
    tasks,
    today=date(2027, 1, 6)
)

assert len(overdue) == 2

high_tasks = get_high_priority_tasks(tasks)

for task in high_tasks:
    print(task["title"], "-", task["priority"])

assert len(high_tasks) == 1

print("Scheduler tests passed!")

