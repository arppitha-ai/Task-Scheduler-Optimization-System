def display_timeline(timeline):

    print("\n===== EXECUTION TIMELINE =====\n")

    for item in timeline:

        status = "ON TIME"

        if not item["met"]:
            status = "MISSED"

        print(
            f"{item['task_id']} | "
            f"Resource: {item['resource']} | "
            f"Start: {item['start']} | "
            f"End: {item['end']} | "
            f"Deadline: {item['deadline']} | "
            f"{status}"
        )


def display_metrics(metrics):

    print("\n===== PERFORMANCE REPORT =====\n")

    print(
        f"Total Tasks        : "
        f"{metrics['total_tasks']}"
    )

    print(
        f"On-Time Tasks      : "
        f"{metrics['on_time_tasks']}"
    )

    print(
        f"Missed Tasks       : "
        f"{metrics['missed_tasks']}"
    )

    print(
        f"Success Rate       : "
        f"{metrics['success_rate']:.2f}%"
    )

    print(
        f"Average Priority   : "
        f"{metrics['average_priority']:.2f}"
    )

    print(
        f"Total Work Hours   : "
        f"{metrics['total_hours']}"
    )