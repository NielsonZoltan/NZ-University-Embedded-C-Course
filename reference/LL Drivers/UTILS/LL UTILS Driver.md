---
tags: [reference, index, ll, module-utils]
status: stub
gen: 029c9a4ea23c
---
# LL UTILS Driver

ST's thin, register-level **LL** (low-layer) driver for UTILS. Source files: `stm32l4xx_ll_utils*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_GetFlashSize]] | Get Flash memory size |
| [[LL_GetPackageType]] | Get Package type |
| [[LL_GetUID_Word0]] | Get Word0 of the unique device identifier (UID based on 96 bits) |
| [[LL_GetUID_Word1]] | Get Word1 of the unique device identifier (UID based on 96 bits) |
| [[LL_GetUID_Word2]] | Get Word2 of the unique device identifier (UID based on 96 bits) |
| [[LL_Init1msTick]] | This function configures the Cortex-M SysTick source to have 1ms time base. |
| [[LL_InitTick]] | This function configures the Cortex-M SysTick source of the time base. |
| [[LL_PLL_ConfigSystemClock_HSE]] | This function configures system clock with HSE as clock source of the PLL |
| [[LL_PLL_ConfigSystemClock_HSI]] | This function configures system clock at maximum frequency with HSI as clock source of the PLL |
| [[LL_PLL_ConfigSystemClock_MSI]] | This function configures system clock with MSI as clock source of the PLL |
| [[LL_SetFlashLatency]] | Update number of Flash wait states in line with new frequency and current voltage range. |
| [[LL_SetSystemCoreClock]] | This function sets directly SystemCoreClock CMSIS variable. |
| [[LL_mDelay]] | This function provides accurate delay (in milliseconds) based on SysTick counter flag |

## Related
- [[HAL Utilities]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
