class Resource:
    def __init__(
        self,
        resource_id,
        skills,
        shift_start,
        shift_end,
        max_hours
    ):
        self.resource_id = resource_id
        self.skills = skills
        self.shift_start = shift_start
        self.shift_end = shift_end
        self.max_hours = max_hours

    def __str__(self):
        return (
            f"{self.resource_id} | "
            f"Skills: {self.skills} | "
            f"Shift: {self.shift_start}-{self.shift_end} | "
            f"Max Hours: {self.max_hours}"
        )