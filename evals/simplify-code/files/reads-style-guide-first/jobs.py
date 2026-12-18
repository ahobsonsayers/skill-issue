from typing import NamedTuple


class Job(NamedTuple):
    queue: str
    payload: str
    priority: int
    timeout: int


def estimate_timeout(payload: str) -> int:
    return 10 + len(payload)


def submit_job(queue: str | None, payload: str, priority: int) -> Job | None:
    if queue is not None:
        if payload:
            timeout = estimate_timeout(payload)
            return Job(queue, payload, priority, timeout)

    return None
