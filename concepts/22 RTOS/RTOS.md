---
tags: [concept, rtos, group-concepts]
status: seed
aliases: ["real-time operating system"]
---
# RTOS

## The idea
A small OS that schedules tasks by priority with predictable timing. FreeRTOS is the most common.

## Why it matters
When a superloop grows several jobs with different deadlines, an RTOS lets each be written as its own task and preempts low-priority work as soon as urgent work is ready, so response time no longer depends on how long the rest of the loop takes. The costs are RAM for every task stack, new bug classes (races, deadlock, priority inversion) and a kernel to configure.

## In our designs
- The NUCLEO-L412KB has 40 KB SRAM, enough for FreeRTOS and a handful of tasks with sensibly sized stacks.
- Start with a superloop plus interrupts; move to an RTOS when timing between jobs starts to fight.

## Related
- [[FreeRTOS]]
- [[Task]]
- [[Preemptive Scheduler]]
- [[RTOS - Index]]

## Check yourself
- What does preemption give you that a superloop with interrupts doesn't?
- Name two bugs an RTOS makes possible that a superloop doesn't have.

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- ST UM1722, *Developing applications on STM32Cube with RTOS*.

