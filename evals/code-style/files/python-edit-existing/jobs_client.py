import json
from typing import NamedTuple

import httpx

QUEUE_PATH = "/api/v1/queues"

# ==== Helpers ====


class JobRef(NamedTuple):
    job_id: str
    queue: str


def load_job(client, job_id):
    # The API returns 202 before the job is cancelled, so callers must poll
    response = client.get(QUEUE_PATH + "/" + job_id)
    return json.loads(response.read())["job"]
