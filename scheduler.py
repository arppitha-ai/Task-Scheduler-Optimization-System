import heapq


def create_priority_schedule(tasks):

    heap = []

    # Create max-priority heap
    for task in tasks:

        heapq.heappush(
            heap,
            (
                -task.priority,   # Higher priority first
                task.deadline,    # Earlier deadline first
                task.task_id,
                task
            )
        )

    schedule = []

    while heap:

        _, _, _, task = heapq.heappop(heap)

        schedule.append(task)

    return schedule