---
tags: [index, rtos]
status: index
gen: 56e224ded9b0
---
# RTOS - Index

Real-time operating systems: running several tasks with priorities and proper synchronisation. An optional advanced topic in the course.

## Concepts
- [[RTOS]]: A small OS that schedules tasks by priority with predictable timing
- [[Task]]: An independent function with its own stack and priority, scheduled by the RTOS
- [[Task States]]: Running, Ready, Blocked or Suspended
- [[Scheduler]]: The RTOS part that decides which task runs next
- [[Round-Robin Scheduling]]: Tasks of equal priority taking turns, each for a time slice
- [[Time Slicing]]: Switching between equal-priority tasks on each tick
- [[RTOS Tick]]: The periodic interrupt (often SysTick at 1 kHz) that drives RTOS timing
- [[Tickless Idle]]: Stopping the tick when nothing is due so the chip can sleep longer
- [[Idle Task]]: The lowest-priority task, run when nothing else is ready; a good place to sleep
- [[Task Stack]]: Each task's own stack
- [[Task Priority]]: A number setting which ready task runs first
- [[Rate-Monotonic Scheduling]]: Giving higher priority to tasks with shorter periods
- [[Blocking Call]]: A call that puts the task to sleep until something happens (data arrives, a timeout passes)

## Synchronisation
- [[Semaphore]]: A counter tasks wait on and signal; used for signalling events or counting resources
- [[Binary Semaphore]]: A semaphore that is 0 or 1, used to signal an event, e.g
- [[Counting Semaphore]]: A semaphore counting available resources or pending events
- [[Mutex]]: A lock for mutual exclusion that knows its owner and supports priority inheritance
- [[Recursive Mutex]]: A mutex the same task can take several times
- [[Priority Inheritance]]: A task holding a mutex temporarily gets the priority of the highest task waiting for it, preventing priority inversion
- [[Message Queue]]: A thread-safe FIFO for passing data between tasks and from ISRs
- [[Event Group]]: A set of bits tasks can wait on, any or all
- [[Task Notification]]: FreeRTOS's lightweight direct signal to one task, faster than a semaphore
- [[RTOS Software Timer]]: A timer managed by the RTOS that calls a function after a delay or periodically
- [[ISR-Safe API]]: RTOS functions that may be called from an interrupt (FreeRTOS FromISR versions)
- [[Max Syscall Interrupt Priority]]: In FreeRTOS on Cortex-M, interrupts above this priority must not call RTOS functions

## FreeRTOS
- [[FreeRTOS]]: A widely used open-source RTOS (MIT licence), supported in STM32CubeMX via CMSIS-RTOS
- [[CMSIS-RTOS]]: ARM's standard RTOS API (osThreadNew, osDelay) that ST wraps around FreeRTOS
- [[FreeRTOSConfig.h]]: The configuration header for FreeRTOS: tick rate, priorities, heap size, features
- [[FreeRTOS Heap Schemes]]: heap_1 to heap_5: allocators from never-free to coalescing
- [[Static Task Allocation]]: Creating tasks and queues with memory you provide, avoiding the heap
- [[Stack Overflow Hook]]: A FreeRTOS callback called when a task's stack overflow is detected
- [[Idle Hook]]: A FreeRTOS callback run from the idle task
- [[Zephyr]]: A Linux Foundation RTOS with device trees, drivers and networking built in
- [[ThreadX]]: An RTOS now used by ST in its newer Cube packages
- [[Embedded Linux]]: Linux on a microprocessor: a full OS, not real-time by default

## Related
- [[Firmware - Map]]
