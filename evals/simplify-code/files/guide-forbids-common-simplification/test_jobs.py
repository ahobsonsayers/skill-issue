from jobs import Job, failed_ids

assert failed_ids([Job("JOB-001", True), Job("JOB-002", False)]) == ["JOB-001"]
assert failed_ids([]) == []
print("ok")
