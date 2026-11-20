---
tags: [index, interrupts]
status: index
gen: 3ade23982059
---
# Interrupts and Concurrency - Index

Code that runs "at the same time" as other code: interrupt handlers, DMA and threads. The source of the hardest bugs. Module 4 of the course.

## Interrupts
- [[Interrupt Service Routine]]: The function the CPU runs when an interrupt fires
- [[Interrupt Flag]]: A peripheral status bit saying an event happened
- [[Clearing Interrupt Flags]]: Writing the right bit (often write-1-to-clear) to acknowledge an interrupt
- [[Write-1-to-Clear]]: A register bit cleared by writing 1 to it, so a plain write can't accidentally clear other flags
- [[Interrupt Enable]]: Each interrupt needs enabling both in the peripheral and in the NVIC
- [[Polling]]: Repeatedly checking a status flag instead of using an interrupt
- [[Busy Waiting]]: Spinning in a loop until something happens
- [[Interrupt Storm]]: An interrupt firing continuously (flag not cleared, or a noisy input) so the main loop never runs
- [[Deferred Interrupt Processing]]: Doing minimal work in the ISR and the rest in the main loop or a task
- [[Flag Variable]]: A volatile variable an ISR sets and the main loop checks and clears
- [[Event Queue]]: A queue of events posted by ISRs and handled by the main loop
- [[Interrupt-Safe Function]]: A function safe to call from an ISR: short, non-blocking and reentrant
- [[Blocking in an ISR]]: Waiting (HAL_Delay, polling, printf) inside an ISR

## Shared data
- [[Shared Data Problem]]: Data used by both an ISR and the main loop can be read half-updated
- [[Race Condition]]: A bug where the result depends on the exact timing of two contexts
- [[Atomic Operation]]: An operation that can't be interrupted part-way
- [[Read-Modify-Write]]: Reading a value, changing it and writing it back: three steps an interrupt can land between
- [[Torn Read]]: Reading a multi-word value while it is being updated, getting half old and half new
- [[Critical Section]]: A short stretch of code run with interrupts disabled so shared data can be changed safely
- [[Saving and Restoring Interrupt State]]: Saving PRIMASK before disabling interrupts and restoring it after, so critical sections can nest
- [[Lock-Free Programming]]: Sharing data safely without disabling interrupts, e.g
- [[Single Producer Single Consumer]]: One writer and one reader of a structure, which lets a ring buffer work without locks
- [[Memory Ordering]]: The order in which memory accesses become visible to other bus masters
- [[volatile Is Not Atomic]]: volatile forces real accesses but does not make read-modify-write atomic or provide locking
- [[C11 Atomics]]: _Atomic types and atomic_* functions from stdatomic.h

## Concurrency concepts
- [[Concurrency]]: Several tasks in progress at once, interleaved on one CPU
- [[Parallelism]]: Several tasks executing at literally the same time, on several cores or hardware units
- [[Context]]: Everything that defines where a piece of code is running: registers, stack, priority
- [[Context Switch]]: Saving one task's context and restoring another's
- [[Mutual Exclusion]]: Making sure only one context uses a resource at a time
- [[Deadlock]]: Two contexts each waiting for something the other holds, forever
- [[Livelock]]: Contexts keep responding to each other but none makes progress
- [[Starvation]]: A low-priority task never getting to run
- [[Priority Inversion]]: A high-priority task stuck waiting for a low-priority one that holds a lock while a medium task runs
- [[Determinism]]: Code that always takes a predictable time
- [[Jitter]]: Variation in the timing of something that should be periodic
- [[Real-Time System]]: A system that must respond within a deadline; correctness depends on timing
- [[Hard Real-Time]]: Missing a deadline is a failure (motor control, airbags)
- [[Soft Real-Time]]: Missing a deadline degrades quality but isn't a failure (audio glitches)
- [[Worst-Case Execution Time]]: The longest a piece of code can take; needed to prove deadlines are met
- [[Interrupt Load]]: The fraction of CPU time spent in interrupt handlers

## Related
- [[Firmware - Map]]
