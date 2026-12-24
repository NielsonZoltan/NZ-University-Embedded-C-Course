---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Rate Limiting

## The idea
Allowing an action at most N times per period.

## Why it matters
Rate limiting stops something happening too often: log messages flooding a UART, retries hammering a bus, a button triggering repeated actions. A token bucket allows short bursts but caps the average.

## In our designs
- Implement with a tick counter: refill tokens from `HAL_GetTick()` deltas, spend one per action, skip the action when none are left.
- Rate-limit error logging in ISR-driven paths so one fault can't starve the rest of the system.

## Related
- [[Timer]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- How does a token bucket allow bursts but limit the average rate?
- Why rate-limit a repeating error message?

## My notes


## Sources
- Token bucket: Tanenbaum and Wetherall, *Computer Networks*, 5th ed., traffic shaping section (general practice).
