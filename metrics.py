def calculate_metrics(timeline):

    total_tasks = len(timeline)

    on_time_tasks = 0
    missed_tasks = 0

    total_priority = 0
    total_hours = 0

    for item in timeline:

        if item["met"]:
            on_time_tasks += 1
        else:
            missed_tasks += 1

        total_priority += item["priority"]

        total_hours += (
            item["end"] - item["start"]
        )

    success_rate = (
        on_time_tasks / total_tasks
    ) * 100

    average_priority = (
        total_priority / total_tasks
    )

    return {
        "total_tasks": total_tasks,
        "on_time_tasks": on_time_tasks,
        "missed_tasks": missed_tasks,
        "success_rate": success_rate,
        "average_priority": average_priority,
        "total_hours": total_hours
    }