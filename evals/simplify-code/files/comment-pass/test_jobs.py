from jobs import estimate_timeout, next_priority

assert estimate_timeout("x") == 11
assert next_priority(1) == 2
print("ok")
