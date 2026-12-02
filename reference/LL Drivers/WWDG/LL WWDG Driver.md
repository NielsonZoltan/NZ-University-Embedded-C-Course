---
tags: [reference, index, ll, module-wwdg]
status: stub
gen: 8f9b884dbddb
---
# LL WWDG Driver

ST's thin, register-level **LL** (low-layer) driver for WWDG. Source files: `stm32l4xx_ll_wwdg*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_WWDG_ClearFlag_EWKUP]] | Clear WWDG Early Wakeup Interrupt Flag (EWIF) |
| [[LL_WWDG_Enable]] | Enable Window Watchdog. The watchdog is always disabled after a reset. |
| [[LL_WWDG_EnableIT_EWKUP]] | Enable the Early Wakeup Interrupt. |
| [[LL_WWDG_GetCounter]] | Return current Watchdog Counter Value (7 bits counter value) |
| [[LL_WWDG_GetPrescaler]] | Return current Watchdog Prescaler Value |
| [[LL_WWDG_GetWindow]] | Return current Watchdog Window Value (7 bits value) |
| [[LL_WWDG_IsActiveFlag_EWKUP]] | Indicates if the WWDG Early Wakeup Interrupt Flag is set or not. |
| [[LL_WWDG_IsEnabled]] | Checks if Window Watchdog is enabled |
| [[LL_WWDG_IsEnabledIT_EWKUP]] | Check if Early Wakeup Interrupt is enabled |
| [[LL_WWDG_SetCounter]] | Set the Watchdog counter value to provided value (7-bits T[6:0]) |
| [[LL_WWDG_SetPrescaler]] | Set the time base of the prescaler (WDGTB). |
| [[LL_WWDG_SetWindow]] | Set the Watchdog Window value to be compared to the downcounter (7-bits W[6:0]). |

## Related
- [[Window Watchdog]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
