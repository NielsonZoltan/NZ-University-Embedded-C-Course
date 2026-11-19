---
tags: [reference, index, ll, module-iwdg]
status: stub
gen: f21c16ee696e
---
# LL IWDG Driver

ST's thin, register-level **LL** (low-layer) driver for IWDG. Source files: `stm32l4xx_ll_iwdg*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_IWDG_DisableWriteAccess]] | Disable write access to IWDG_PR, IWDG_RLR and IWDG_WINR registers |
| [[LL_IWDG_Enable]] | Start the Independent Watchdog |
| [[LL_IWDG_EnableWriteAccess]] | Enable write access to IWDG_PR, IWDG_RLR and IWDG_WINR registers |
| [[LL_IWDG_GetPrescaler]] | Get the selected prescaler of the IWDG |
| [[LL_IWDG_GetReloadCounter]] | Get the specified IWDG down-counter reload value |
| [[LL_IWDG_GetWindow]] | Get the high limit of the window value specified. |
| [[LL_IWDG_IsActiveFlag_PVU]] | Check if flag Prescaler Value Update is set or not |
| [[LL_IWDG_IsActiveFlag_RVU]] | Check if flag Reload Value Update is set or not |
| [[LL_IWDG_IsActiveFlag_WVU]] | Check if flag Window Value Update is set or not |
| [[LL_IWDG_IsReady]] | Check if all flags Prescaler, Reload & Window Value Update are reset or not |
| [[LL_IWDG_ReloadCounter]] | Reloads IWDG counter with value defined in the reload register |
| [[LL_IWDG_SetPrescaler]] | Select the prescaler of the IWDG |
| [[LL_IWDG_SetReloadCounter]] | Specify the IWDG down-counter reload value |
| [[LL_IWDG_SetWindow]] | Specify high limit of the window value to be compared to the down-counter. |

## Related
- [[Independent Watchdog]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
