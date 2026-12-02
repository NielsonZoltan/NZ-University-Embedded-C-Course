---
tags: [reference, index, hal, module-wwdg]
status: stub
gen: 93bc217af4a2
---
# HAL WWDG Driver

ST's high-level **HAL** driver for WWDG. Source files: `stm32l4xx_hal_wwdg*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_WWDG_EarlyWakeupCallback]] | WWDG Early Wakeup callback. |
| [[HAL_WWDG_IRQHandler]] | Handle WWDG interrupt request. |
| [[HAL_WWDG_Init]] | Initialize the WWDG according to the specified. parameters in the WWDG_InitTypeDef of associated handle. |
| [[HAL_WWDG_MspInit]] | Initialize the WWDG MSP. |
| [[HAL_WWDG_Refresh]] | Refresh the WWDG. |
| [[HAL_WWDG_RegisterCallback]] | Register a User WWDG Callback To be used instead of the weak (surcharged) predefined callback |
| [[HAL_WWDG_UnRegisterCallback]] | Unregister a WWDG Callback WWDG Callback is redirected to the weak (surcharged) predefined callback |

## Related
- [[Window Watchdog]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
