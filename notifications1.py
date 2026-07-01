notifications = [
    {"title": "Placement Drive", "priority": 10, "unread": True},
    {"title": "Exam Schedule", "priority": 8, "unread": True},
    {"title": "Workshop", "priority": 5, "unread": False},
    {"title": "Fee Reminder", "priority": 9, "unread": True}
]

unread = [n for n in notifications if n["unread"]]
unread.sort(key=lambda x: x["priority"], reverse=True)

print("Top Notifications")
for i, n in enumerate(unread[:10], start=1):
    print(f"{i}. {n['title']} - Priority {n['priority']}")