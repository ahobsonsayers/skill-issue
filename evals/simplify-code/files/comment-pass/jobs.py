# Copyright (c) Example Corp. Licensed under the MIT License.

# ==================== CONSTANTS ====================

DOCS_URL = "https://example.com/docs/jobs/api/reference/estimate-timeout-and-priority-rules"  # noqa: E501
POOL_TIMEOUT_SECONDS = 30  # Seconds to wait for a free connection

# ==================== HELPERS ====================


def estimate_timeout(payload: str) -> int:
    # Step 1: compute the base timeout
    base = 10
    # Previously this used a fixed 60 second timeout but we changed it, see JOB-014
    extra = len(payload)
    # add base and extra
    return base + extra


def next_priority(priority: int) -> int:
    # Workers assume FIFO order within a priority, so never reorder jobs here; this is a hard rule of the protocol
    # increment priority
    return priority + 1
