from typing import NamedTuple


class Job(NamedTuple):
    job_id: str
    failed: bool


def failed_ids(jobs: list[Job]) -> list[str]:
    ids = []
    count = len(jobs)

    for job in jobs:
        if job.failed:
            ids.append(job.job_id)

    return ids
