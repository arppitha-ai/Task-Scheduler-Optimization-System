def save_report(timeline, metrics):

    with open(
        "outputs/schedule_report.txt",
        "w"
    ) as file:

        file.write(
            "TASK SCHEDULER OPTIMIZATION REPORT\n"
        )

        file.write(
            "=" * 40 + "\n\n"
        )

        file.write(
            "EXECUTION TIMELINE\n\n"
        )

        for item in timeline:

            status = "ON TIME"

            if not item["met"]:
                status = "MISSED"

            file.write(
                f"{item['task_id']} | "
                f"Resource: {item['resource']} | "
                f"Start: {item['start']} | "
                f"End: {item['end']} | "
                f"Deadline: {item['deadline']} | "
                f"{status}\n"
            )

        file.write("\n")

        file.write(
            "PERFORMANCE REPORT\n\n"
        )

        file.write(
            f"Total Tasks      : {metrics['total_tasks']}\n"
        )

        file.write(
            f"On-Time Tasks    : {metrics['on_time_tasks']}\n"
        )

        file.write(
            f"Missed Tasks     : {metrics['missed_tasks']}\n"
        )

        file.write(
            f"Success Rate     : {metrics['success_rate']:.2f}%\n"
        )

        file.write(
            f"Average Priority : {metrics['average_priority']:.2f}\n"
        )

        file.write(
            f"Total Work Hours : {metrics['total_hours']}\n"
        )

    print(
        "\nReport saved successfully!"
    )

    print(
        "Location: outputs/schedule_report.txt"
    )