from uuid import uuid4

def create_task(title, subject, priority="Medium", due="", minutes=30):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if priority not in ["Low", "Medium", "High"]:
        raise ValueError("Invalid priority")

    if minutes <= 0:
        raise ValueError("Minutes must be positive")

    return {
        "id": uuid4().hex,
        "title": title.strip(),
        "subject": subject,
        "priority": priority,
        "due": due,
        "status": "Pending",
        "minutes": minutes
    }

if __name__ == "__main__":
    task = create_task(
        title="Study Python",
        subject= "Programming",
        priority="High",
        due="2027-01-05",
        minutes=45
    )

    print(task)