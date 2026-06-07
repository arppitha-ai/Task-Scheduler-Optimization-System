class Task:
    def __init__(
        self,
        task_id,
        duration,
        deadline,
        priority,
        skill,
        dependencies
    ):
        self.task_id = task_id
        self.duration = duration
        self.deadline = deadline
        self.priority = priority
        self.skill = skill
        self.dependencies = dependencies

    def __str__(self):
        return (
            f"{self.task_id} | "
            f"Duration: {self.duration}h | "
            f"Deadline: {self.deadline} | "
            f"Priority: {self.priority} | "
            f"Skill: {self.skill} | "
            f"Dependencies: {self.dependencies}"
        )