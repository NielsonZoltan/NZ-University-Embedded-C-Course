---
tags: [concept, rtos, group-freertos]
status: seed
aliases: ["Azure RTOS"]
---
# ThreadX

## The idea
An RTOS now used by ST in its newer Cube packages.

## Why it matters
A small commercial-grade RTOS (formerly Azure RTOS, now Eclipse ThreadX under the MIT licence) with safety certifications. ST ships it in several newer STM32Cube packages, so you will meet it next to FreeRTOS.

## In our designs
- Entry point is `tx_application_define()`; threads are created with `tx_thread_create()`.
- Its preemption-threshold feature lets a thread block preemption only from tasks below a set priority, reducing context switches.

## Related
- [[RTOS]]
- [[RTOS - Index]]

## Check yourself
- What is preemption-threshold, and what problem does it reduce?
- Where would you expect to meet ThreadX rather than FreeRTOS in ST's tools?

## My notes


## Sources
- Eclipse ThreadX documentation, *ThreadX User Guide*, ch. 3 (functional components).

