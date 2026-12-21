def clamp_priority(priority: int) -> int:
    return max(1, min(10, priority))
