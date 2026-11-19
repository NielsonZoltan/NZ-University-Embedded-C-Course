---
tags: [reference, function, hal, module-wwdg]
status: stub
gen: e1ad29956ff2
---
# HAL_WWDG_IRQHandler

**Handle WWDG interrupt request.**

```c
void HAL_WWDG_IRQHandler(WWDG_HandleTypeDef *hwwdg);
```

## Parameters
- `hwwdg`: pointer to a WWDG_HandleTypeDef structure that contains the configuration information for the specified WWDG module.

## Returns
None

## Notes from ST
- The Early Wakeup Interrupt (EWI) can be used if specific safety operations or data logging must be performed before the actual reset is generated. The EWI interrupt is enabled by calling HAL_WWDG_Init function with EWIMode set to WWDG_EWI_ENABLE. When the downcounter reaches the value 0x40, and EWI interrupt is generated and the corresponding Interrupt Service Routine (ISR) can be used to trigger specific actions (such as communications or data logging), before resetting the device.

## Related
- [[HAL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_wwdg.c`
