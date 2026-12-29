---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Time Functions

## The idea
time.h: time_t, struct tm, mktime, strftime. On an MCU, time comes from the RTC.

## Why it matters
`<time.h>` gives calendar types and conversions: `time_t` (seconds since an epoch), `struct tm` (broken-down date), `mktime`, `gmtime`, `strftime`. With no OS, `time()` returns -1 or 0 unless you hook it to a clock.

## In our designs
- The L412's RTC keeps date and time in BCD registers; convert with `struct tm` + `mktime` to get a `time_t` for timestamps, and `strftime` to print them.
- For intervals, use `HAL_GetTick()` (ms since boot) or a timer, not calendar time: the calendar can jump when someone sets it.

## Related
- [[Real-Time Clock]]
- [[C Standard Library - Index]]

## Check yourself
- What is `tm_mon` for March, and `tm_year` for 2026?
- Why not measure a 10 ms timeout with `time()`?

## My notes


## Sources
- `<time.h>`: ISO/IEC 9899:2011 (C11) 7.27; `struct tm` fields (months from 0, years since 1900): 7.27.1 paragraph 4; `mktime`: 7.27.2.3; `strftime`: 7.27.3.5.
- STM32L4 RTC calendar registers: ST RM0394, RTC chapter.
