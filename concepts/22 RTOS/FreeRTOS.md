---
tags: [concept, rtos, group-freertos]
status: seed
---
# FreeRTOS

## The idea
A widely used open-source RTOS (MIT licence), supported in STM32CubeMX via CMSIS-RTOS.

## Why it matters
The most widely used RTOS on microcontrollers, under the MIT licence, maintained by Amazon since 2017. It is just a few C files (tasks, queues, lists, timers, event groups) plus a port layer per CPU, so it fits in a few KB of flash. It is what CubeMX adds when you enable an RTOS on an STM32L4.

## In our designs
- The NUCLEO-L412KB is a Cortex-M4F, so the port is `GCC/ARM_CM4F`; it uses SysTick for the tick, PendSV for context switches and SVC to start the first task.
- When FreeRTOS owns SysTick, move the HAL time base to another timer in CubeMX (it warns you to do this).
- Turn on `configASSERT` and stack-overflow checking during development.

## Related
- [[RTOS]]
- [[CMSIS-RTOS]]
- [[RTOS - Index]]

## Check yourself
- Which three Cortex-M exceptions does the FreeRTOS port use, and for what?
- Why does CubeMX tell you to move the HAL time base off SysTick when FreeRTOS is enabled?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- FreeRTOS.org, 'Running the RTOS on a ARM Cortex-M Core' documentation page (interrupt priorities).
- ST UM1722, *Developing applications on STM32Cube with RTOS*.

