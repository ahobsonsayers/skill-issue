class JobStore:
    def __init__(self) -> None:
        self.jobs: dict[str, str] = {}

    def add(self, job_id: str, status: str) -> None:
        self.jobs[job_id] = status

    def cancel(self, job_id: str) -> None:
        if job_id not in self.jobs:
            raise KeyError(job_id)

        self.jobs[job_id] = "cancelled"
