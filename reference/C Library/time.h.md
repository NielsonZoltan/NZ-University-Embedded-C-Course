---
tags: [reference, index, c-library]
status: stub
gen: 4331f93135cf
---
# time.h

The C library header `<time.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[asctime()]] | Format broken-down time as text (not thread-safe) |
| [[asctime_r()]] |  |
| [[clock()]] | Processor time used by the program |
| [[clock_getcpuclockid()]] |  |
| [[clock_getenable_attr()]] |  |
| [[clock_getres()]] |  |
| [[clock_gettime()]] |  |
| [[clock_nanosleep()]] |  |
| [[clock_setenable_attr()]] |  |
| [[clock_settime()]] |  |
| [[ctime()]] | Format a time_t as local-time text |
| [[ctime_r()]] |  |
| [[difftime()]] | Difference between two time_t values, in seconds |
| [[getdate()]] |  |
| [[getdate_r()]] |  |
| [[gmtime()]] | Convert time_t to broken-down UTC time |
| [[gmtime_r()]] |  |
| [[localtime()]] | Convert time_t to broken-down local time |
| [[localtime_r()]] |  |
| [[mktime()]] | Convert broken-down local time to time_t |
| [[nanosleep()]] |  |
| [[strftime()]] | Format broken-down time into a buffer |
| [[strftime_l()]] |  |
| [[strptime()]] |  |
| [[strptime_l()]] |  |
| [[time()]] | Current calendar time |
| [[timer_create()]] |  |
| [[timer_delete()]] |  |
| [[timer_getoverrun()]] |  |
| [[timer_gettime()]] |  |
| [[timer_settime()]] |  |
| [[tzset()]] |  |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
