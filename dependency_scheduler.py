from collections import defaultdict, deque


def topological_sort(tasks):

    graph = defaultdict(list)
    indegree = defaultdict(int)

    task_lookup = {}

    for task in tasks:
        task_lookup[task.task_id] = task
        indegree[task.task_id] = 0

    for task in tasks:

        for dependency in task.dependencies:

            graph[dependency].append(task.task_id)

            indegree[task.task_id] += 1

    queue = deque()

    for task in tasks:

        if indegree[task.task_id] == 0:
            queue.append(task.task_id)

    ordered_tasks = []

    while queue:

        current = queue.popleft()

        ordered_tasks.append(
            task_lookup[current]
        )

        for neighbor in graph[current]:

            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return ordered_tasks