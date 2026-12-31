---
tags: [concept, rtos, group-concepts]
status: seed
---
# Rate-Monotonic Scheduling

## The idea
Giving higher priority to tasks with shorter periods.

## Why it matters
A simple, provably good way to assign fixed priorities to periodic tasks: shorter period means higher priority. Liu and Layland showed that n tasks always meet their deadlines if total CPU use is at most n(2^(1/n) - 1): about 83% for 2 tasks, 78% for 3, and approaching 69% (ln 2) for many.

## In our designs
- Rank periodic tasks by period: a 1 ms control loop above a 10 ms sensor read above a 100 ms UI update.
- The bound is sufficient, not necessary: a set above it may still be schedulable, which response-time analysis can check.

## Related
- [[Task Priority]]
- [[RTOS - Index]]

## Check yourself
- Three tasks use 30%, 25% and 20% of the CPU. Does the rate-monotonic bound guarantee them?
- Why give the shortest-period task the highest priority rather than the 'most important' one?

## My notes


## Sources
- Liu and Layland, 'Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment', *JACM* 20(1), 1973.

