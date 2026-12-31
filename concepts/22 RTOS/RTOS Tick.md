---
tags: [concept, rtos, group-concepts]
status: seed
---
# RTOS Tick

## The idea
The periodic interrupt (often SysTick at 1 kHz) that drives RTOS timing.

## Why it matters
The tick sets the time unit for every delay and timeout and the rate of time slicing. A faster tick gives finer timing but more interrupt overhead; most projects use 1 kHz. Delays are counted in whole ticks, so `vTaskDelay(1)` can return anywhere from just after the call to one full tick later.

## In our designs
- `configTICK_RATE_HZ` 1000 gives 1 ms ticks; write delays as `pdMS_TO_TICKS(ms)` so they survive a tick-rate change.
- For fixed-rate loops use `xTaskDelayUntil()` (older name `vTaskDelayUntil`), which does not drift like `vTaskDelay` does.
- On Cortex-M the tick is SysTick by default.

## Related
- [[SysTick]]
- [[Tickless Idle]]
- [[RTOS - Index]]

## Check yourself
- Why can `vTaskDelay(1)` be almost no delay at all?
- Why does a loop with `vTaskDelay(pdMS_TO_TICKS(10))` run slower than 100 Hz?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- FreeRTOS.org, 'Customisation' (FreeRTOSConfig.h) documentation page.

