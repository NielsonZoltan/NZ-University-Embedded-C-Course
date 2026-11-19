---
tags: [reference, function, hal, module-core]
status: stub
gen: 20de96d454a1
---
# HAL_InitTick

**This function configures the source of the time base: The time source is configured to have 1ms time base with a dedicated Tick interrupt priority.**

```c
HAL_StatusTypeDef HAL_InitTick(uint32_t TickPriority);
```

## Parameters
- `TickPriority`: Tick interrupt priority.

## Returns
HAL status

## Notes from ST
- This function is called automatically at the beginning of program after reset by HAL_Init() or at any time when clock is reconfigured by HAL_RCC_ClockConfig().
- In the default implementation, SysTick timer is the source of time base. It is used to generate interrupts at regular time intervals. Care must be taken if HAL_Delay() is called from a peripheral ISR process, The SysTick interrupt must have higher priority (numerically lower) than the peripheral interrupt. Otherwise the caller ISR process will be blocked. The function is declared as __weak to be overwritten in case of other implementation in user file.

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
