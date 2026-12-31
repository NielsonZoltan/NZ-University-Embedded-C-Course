---
tags: [concept, rtos, group-concepts]
status: seed
---
# Scheduler

## The idea
The RTOS part that decides which task runs next.

## Why it matters
The scheduler decides, at every tick, interrupt exit and blocking call, which ready task runs. In FreeRTOS it is fixed-priority preemptive: the highest-priority ready task always runs, with time slicing among equals. Knowing its rule is how you predict which task runs next.

## In our designs
- `vTaskStartScheduler()` never returns unless there wasn't enough heap to create the idle or timer task: put an error trap after it.
- `vTaskSuspendAll()`/`xTaskResumeAll()` stop task switches without disabling interrupts.
- On Cortex-M the context switch itself runs in the PendSV handler at the lowest interrupt priority.

## Related
- [[Preemptive Scheduler]]
- [[Round-Robin Scheduling]]
- [[RTOS - Index]]

## Check yourself
- What should the code after `vTaskStartScheduler()` do, and when does it run?
- Why is PendSV set to the lowest interrupt priority?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- FreeRTOS.org, 'Running the RTOS on a ARM Cortex-M Core' documentation page (interrupt priorities).

