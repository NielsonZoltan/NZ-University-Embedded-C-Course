---
tags: [concept, c, group-control-flow]
status: seed
---
# Switch Statement

## The idea
Jumps to the case matching a value. Without break, execution falls through to the next case.

```c
typedef enum { ST_IDLE, ST_RUN, ST_FAULT } state_t;

switch (state) {
case ST_IDLE:
    if (start_pressed) state = ST_RUN;
    break;
case ST_RUN:
    run_motor();
    if (fault) state = ST_FAULT;
    break;
case ST_FAULT:
    stop_motor();
    break;
default:            // should never happen: treat as a fault
    state = ST_FAULT;
    break;
}
```

Rules: the switch value must be an integer type (enums count); case labels must be constant
integer expressions; cases can't repeat. Several cases can share code by stacking labels.

## Why it matters
- It's the natural shape of a [[State Machine]], which is how most embedded logic (protocol
  parsers, button handling, motor states) is written.
- A missing `break` is a silent bug: the next case runs too. If you mean to fall through, say so
  with a `/* fallthrough */` comment (C23 adds a standard `fallthrough` attribute for this) so the compiler and readers know.
- Compilers turn dense switches into a jump table: fast and constant-time.

## In our designs
- Switch on an `enum`, and build with `-Wall`: GCC's `-Wswitch` warns if you forgot an enum value
  (as long as there's no `default`). Some teams leave out `default` for that reason and handle
  "impossible" values after the switch; [[MISRA C]] requires a `default`. Pick one and be consistent.
- `-Wimplicit-fallthrough` (in `-Wextra`) catches missing `break`s.
- HAL callbacks often switch on which peripheral called them (`if (huart->Instance == USART2)`
  is the if-chain version).

## Related
- [[Fallthrough]]
- [[Enumeration]]
- [[C Language Basics - Index]]

## Check yourself
- What runs when `state == ST_IDLE` if the first `break` is missing?
- Why can't you `switch` on a string in C?
- What does `-Wswitch` catch, and why does a `default:` label hide it?

## My notes


## Sources
- The switch statement: ISO/IEC 9899:2011 (C11) 6.8.4.2.
- `-Wswitch`, `-Wimplicit-fallthrough`: see [[GCC Options - Warnings]].
- MISRA C:2012 Rule 16.4 (every switch has a default): general practice, not checked against the MISRA document.
