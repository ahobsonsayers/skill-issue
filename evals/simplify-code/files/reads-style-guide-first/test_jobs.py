from jobs import Job, submit_job

assert submit_job("default", "x", 1) == Job("default", "x", 1, 11)
assert submit_job(None, "x", 1) is None
assert submit_job("default", "", 1) is None
print("ok")
