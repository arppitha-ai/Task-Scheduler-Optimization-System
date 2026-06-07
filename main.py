import sys

sys.path.append("src")

from data_loader import load_tasks
from data_loader import load_resources
from validator import validate_tasks
from scheduler import create_priority_schedule
from dependency_scheduler import topological_sort
from timeline_scheduler import generate_timeline
from metrics import calculate_metrics
from report import display_timeline
from report import display_metrics
from export_report import save_report


# Load Tasks
tasks = load_tasks("data/tasks.csv")

# Load Resources
resources = load_resources("data/resources.csv")


# Validate Tasks
errors = validate_tasks(tasks)

print("\n===== VALIDATION =====\n")

if errors:
    for error in errors:
        print(error)
else:
    print("All tasks are valid.")


# Display Task List
print("\n===== TASK LIST =====\n")

for task in tasks:
    print(task)


# Display Resource List
print("\n===== RESOURCE LIST =====\n")

for resource in resources:
    print(resource)


# Priority Queue Schedule
print("\n===== PRIORITY SCHEDULE =====\n")

priority_schedule = create_priority_schedule(tasks)

for position, task in enumerate(priority_schedule, start=1):

    print(
        f"{position}. "
        f"{task.task_id} "
        f"(Priority={task.priority}, Deadline={task.deadline})"
    )


# Dependency Order (Topological Sort)
print("\n===== DEPENDENCY ORDER =====\n")

dependency_schedule = topological_sort(tasks)

for position, task in enumerate(
    dependency_schedule,
    start=1
):

    print(
        f"{position}. "
        f"{task.task_id}"
    )


# Generate Timeline
timeline = generate_timeline(
    dependency_schedule,
    resources
)

display_timeline(timeline)


# Calculate Metrics
metrics = calculate_metrics(
    timeline
)

display_metrics(metrics)


# Save Report
save_report(
    timeline,
    metrics
)