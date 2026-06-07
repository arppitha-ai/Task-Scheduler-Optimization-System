def generate_timeline(tasks, resources):

    timeline = []

    current_time = 0

    for task in tasks:

        assigned_resource = None

        for resource in resources:

            if task.skill in resource.skills:
                assigned_resource = resource
                break

        start_time = current_time
        end_time = start_time + task.duration

        deadline_met = end_time <= task.deadline

        timeline.append({
            "task_id": task.task_id,
            "resource": assigned_resource.resource_id,
            "start": start_time,
            "end": end_time,
            "deadline": task.deadline,
            "met": deadline_met,
            "priority": task.priority
        })

        current_time = end_time

    return timeline
