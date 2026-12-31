---
tags: [concept, stm32, group-documents]
status: seed
---
# Programming Manual

## The idea
ARM core details for ST chips: instruction set, core peripherals (PM0214 for Cortex-M4).

## Why it matters
The Cortex-M4 core is Arm's design, so its instruction set, exception model, NVIC, SysTick, MPU and FPU are described in the programming manual (PM0214), not in RM0394. When a question is about the core rather than an ST peripheral, look here.

## In our designs
- SysTick, NVIC priority registers, fault status registers and the FPU control register are all in PM0214.
- The STM32L412 implements 4 NVIC priority bits; PM0214 describes the general register layout.

## Related
- [[ARM Cortex-M4]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Which document describes SysTick on the STM32L412: RM0394 or PM0214?
- Where would you look to decode the CFSR after a HardFault?

## My notes


## Sources
- ST PM0214, *STM32 Cortex-M4 MCUs and MPUs programming manual*.

