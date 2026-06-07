def validate_tasks(tasks):

    task_ids = set()

    errors = []

    for task in tasks:

        if task.task_id in task_ids:
            errors.append(
                f"Duplicate Task ID: {task.task_id}"
            )

        task_ids.add(task.task_id)

        if task.duration <= 0:
            errors.append(
                f"{task.task_id}: Invalid Duration"
            )

        if task.deadline <= 0:
            errors.append(
                f"{task.task_id}: Invalid Deadline"
            )

        if task.priority <= 0:
            errors.append(
                f"{task.task_id}: Invalid Priority"
            )

    return errors