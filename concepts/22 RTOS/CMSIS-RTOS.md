---
tags: [concept, rtos, group-freertos]
status: seed
---
# CMSIS-RTOS

## The idea
ARM's standard RTOS API (osThreadNew, osDelay) that ST wraps around FreeRTOS.

## Why it matters
CubeMX generates RTOS code through this API, so the `osThreadNew`, `osDelay` and `osMessageQueueNew` calls you see in an ST project are CMSIS-RTOS2 wrappers around FreeRTOS. Code written to it can in principle move to another RTOS with a CMSIS-RTOS2 layer (Keil RTX5, ThreadX, Zephyr); in practice the native FreeRTOS calls are better documented and expose more features.

## In our designs
- CubeMX offers CMSIS_V1 or CMSIS_V2 as the FreeRTOS interface; pick V2 for new code.
- Mind the units: `osThreadAttr_t.stack_size` is in bytes, while native `xTaskCreate` takes the stack depth in words.
- Mixing native FreeRTOS calls with CMSIS calls in one project works, since the objects underneath are the same, but pick one style per module.

## Related
- [[FreeRTOS]]
- [[CMSIS]]
- [[RTOS - Index]]

## Check yourself
- What does `osDelay(10)` wait for: 10 ms or 10 ticks? When are they the same?
- Why would you choose the native FreeRTOS API over CMSIS-RTOS2, and why the other way round?

## My notes


## Sources
- Arm, *CMSIS-RTOS2* documentation (CMSIS 5), 'Thread Management' and 'Generic RTOS Interface'.
- ST UM1722, *Developing applications on STM32Cube with RTOS*.

