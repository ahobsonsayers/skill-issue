import os
from dataclasses import dataclass

DEFAULT_PRIORITY = 5


@dataclass(frozen=True)
class Job:
    job_id: str
    status: str
    priority: int = DEFAULT_PRIORITY


class JobStore:
    def __init__(self, directory: str) -> None:
        self.directory = directory
        self.jobs: dict[str, Job] = {}

    def _path(self, job_id: str) -> str:
        return os.path.join(self.directory, f"{job_id}.json")

    def add(self, job_id: str, status: str = "queued") -> Job:
        job = Job(job_id, status)
        self.jobs[job_id] = job

        with open(self._path(job_id), "w") as handle:
            handle.write(status)

        return job

    def cancel(self, job_id: str) -> Job:
        if job_id not in self.jobs:
            raise KeyError(job_id)

        old = self.jobs[job_id]
        self.jobs[job_id] = Job(job_id, "cancelled", old.priority)

        return self.jobs[job_id]

    def purge(self, job_id: str) -> None:
        del self.jobs[job_id]
        os.remove(self._path(job_id))
