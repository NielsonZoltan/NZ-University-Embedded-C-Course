---
tags: [concept, rtos, group-freertos]
status: seed
---
# Zephyr

## The idea
A Linux Foundation RTOS with device trees, drivers and networking built in.

## Why it matters
A full RTOS ecosystem (Apache 2.0, Linux Foundation): a kernel plus drivers, networking, Bluetooth, file systems and a build system, configured with Kconfig and devicetree. Much more comes ready-made than with FreeRTOS, at the cost of a steeper learning curve and its own tools (`west`, CMake).

## In our designs
- Kernel calls look like `k_thread_create`, `k_sem_take`, `k_msgq_put`; in Zephyr a lower priority number is more urgent, and negative priorities are cooperative threads.
- Hardware is described in devicetree, not CubeMX: pins and peripherals come from `.dts` and overlay files.

## Related
- [[RTOS]]
- [[RTOS - Index]]

## Check yourself
- What do Kconfig and devicetree each configure in Zephyr?
- What is the difference between a cooperative and a preemptive thread in Zephyr?

## My notes


## Sources
- Zephyr Project documentation, 'Kernel Services' (threads, scheduling) and 'Devicetree Guide'.

