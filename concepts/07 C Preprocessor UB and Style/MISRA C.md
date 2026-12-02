---
tags: [concept, c-advanced, group-style-and-standards]
status: seed
---
# MISRA C

## The idea
Guidelines for safe C in critical systems, widely used in automotive and industrial firmware.

MISRA C (from the Motor Industry Software Reliability Association) is a set of rules that cut C
down to a safer subset: no [[Undefined Behaviour]], no surprising conversions, predictable
control flow. Current editions are MISRA C:2012 with amendments, consolidated as MISRA C:2023.

Rules are graded **mandatory**, **required** or **advisory**. A project may deviate from a
required rule only with a written, reviewed justification. Compliance is checked with a
[[Static Analysis]] tool, because no one can check hundreds of rules by eye.

Typical rules, in spirit:
- Use fixed-width types; no implicit narrowing or signed/unsigned mixing.
- Every `switch` has a `default`; no fall-through without a clear marker.
- No dynamic memory (`malloc`/`free`) after start-up.
- No recursion; one clear exit path from functions is advised.
- Every non-void function's return value is used or explicitly discarded with `(void)`.

## Why it matters
Functional-safety standards (ISO 26262 for cars, IEC 61508 for industrial, DO-178C for
aviation) expect a coding standard, and MISRA is the usual choice. Even when it isn't required,
its rules catch many real bugs; HAL-style code also often gets reviewed against it.

## In our designs
- We don't (yet) run a MISRA checker in this course. Habits worth adopting now: `-Wall -Wextra
  -Wconversion`, no `malloc` in firmware, explicit casts, a `default` in every switch.
- Flight or safety hardware (some team projects target it) would need a real coding standard and
  a checker such as cppcheck's MISRA add-on or a commercial tool.

## Related
- [[Coding Standard]]
- [[Static Analysis]]
- [[C Preprocessor UB and Style - Index]]

## Check yourself
- What's the difference between a required and an advisory MISRA rule?
- Why does MISRA ban dynamic memory allocation?
- Why does following MISRA need a tool rather than a code review alone?

## My notes


## Sources
- MISRA C:2012 / MISRA C:2023 (MISRA, misra.org.uk). Rule examples above are paraphrased from general knowledge, not checked against the document.
- Safety standards named: ISO 26262, IEC 61508, DO-178C (general practice, not checked against the documents).
