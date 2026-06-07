import csv

from task import Task
from resource_model import Resource


def load_tasks(file_path):
    tasks = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            dependencies = []

            if row["depends_on"]:
                dependencies = row["depends_on"].split("|")

            task = Task(
                task_id=row["task_id"],
                duration=int(row["duration_h"]),
                deadline=int(row["deadline_h"]),
                priority=int(row["priority"]),
                skill=row["skill"],
                dependencies=dependencies
            )

            tasks.append(task)

    return tasks


def load_resources(file_path):

    resources = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            resource = Resource(
                resource_id=row["res_id"],
                skills=row["skills"].split("|"),
                shift_start=int(row["shift_start_h"]),
                shift_end=int(row["shift_end_h"]),
                max_hours=int(row["max_hours_per_day"])
            )

            resources.append(resource)

    return resources