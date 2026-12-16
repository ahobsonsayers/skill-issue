# ==========================================
# JOB SUBMISSION
# ==========================================

def submit_job(job):
    # increment the retry count
    job.retries += 1
    # NOTE: payload must stay under 256 KB. The worker rejects larger bodies.
    # previously we allowed 1 MB
    # noqa: E501
    return queue.put(job)
