---
tags: [reference, index, ll, module-cortex]
status: stub
gen: abfd14efd834
---
# LL CORTEX Driver

ST's thin, register-level **LL** (low-layer) driver for CORTEX. Source files: `stm32l4xx_ll_cortex*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_CPUID_GetConstant]] | Get Constant number |
| [[LL_CPUID_GetImplementer]] | Get Implementer code |
| [[LL_CPUID_GetParNo]] | Get Part number |
| [[LL_CPUID_GetRevision]] | Get Revision number (The p value in the rnpn product revision identifier, indicates patch release) |
| [[LL_CPUID_GetVariant]] | Get Variant number (The r value in the rnpn product revision identifier) |
| [[LL_HANDLER_DisableFault]] | Disable a fault in System handler control register (SHCSR) |
| [[LL_HANDLER_EnableFault]] | Enable a fault in System handler control register (SHCSR) |
| [[LL_LPM_DisableEventOnPend]] | Only enabled interrupts or events can wakeup the processor, disabled interrupts are excluded |
| [[LL_LPM_DisableSleepOnExit]] | Do not sleep when returning to Thread mode. |
| [[LL_LPM_EnableDeepSleep]] | Processor uses deep sleep as its low power mode |
| [[LL_LPM_EnableEventOnPend]] | Enabled events and all interrupts, including disabled interrupts, can wakeup the processor. |
| [[LL_LPM_EnableSleep]] | Processor uses sleep as its low power mode |
| [[LL_LPM_EnableSleepOnExit]] | Configures sleep-on-exit when returning from Handler mode to Thread mode. |
| [[LL_MPU_ConfigRegion]] | Configure and enable a region |
| [[LL_MPU_Disable]] | Disable MPU |
| [[LL_MPU_DisableRegion]] | Disable a region |
| [[LL_MPU_Enable]] | Enable MPU with input options |
| [[LL_MPU_EnableRegion]] | Enable a MPU region |
| [[LL_MPU_IsEnabled]] | Check if MPU is enabled or not |
| [[LL_SYSTICK_DisableIT]] | Disable SysTick exception request |
| [[LL_SYSTICK_EnableIT]] | Enable SysTick exception request |
| [[LL_SYSTICK_GetClkSource]] | Get the SysTick clock source |
| [[LL_SYSTICK_IsActiveCounterFlag]] | This function checks if the Systick counter flag is active or not. |
| [[LL_SYSTICK_IsEnabledIT]] | Checks if the SYSTICK interrupt is enabled or disabled. |
| [[LL_SYSTICK_SetClkSource]] | Configures the SysTick clock source |

## Related
- [[NVIC]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
