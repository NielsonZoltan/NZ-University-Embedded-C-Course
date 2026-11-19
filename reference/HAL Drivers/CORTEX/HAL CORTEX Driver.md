---
tags: [reference, index, hal, module-cortex]
status: stub
gen: f5130b46a253
---
# HAL CORTEX Driver

ST's high-level **HAL** driver for CORTEX. Source files: `stm32l4xx_hal_cortex*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_MPU_ConfigRegion]] | Initialize and configure the Region and the memory to be protected. |
| [[HAL_MPU_Disable]] | Disable the MPU. |
| [[HAL_MPU_DisableRegion]] | Disable the MPU Region. |
| [[HAL_MPU_Enable]] | Enable the MPU. |
| [[HAL_MPU_EnableRegion]] | Enable the MPU Region. |
| [[HAL_NVIC_ClearPendingIRQ]] | Clear the pending bit of an external interrupt. |
| [[HAL_NVIC_DisableIRQ]] | Disable a device specific interrupt in the NVIC interrupt controller. |
| [[HAL_NVIC_EnableIRQ]] | Enable a device specific interrupt in the NVIC interrupt controller. |
| [[HAL_NVIC_GetActive]] | Get active interrupt (read the active register in NVIC and return the active bit). |
| [[HAL_NVIC_GetPendingIRQ]] | Get Pending Interrupt (read the pending register in the NVIC and return the pending bit for the specified interrupt). |
| [[HAL_NVIC_GetPriority]] | Get the priority of an interrupt. |
| [[HAL_NVIC_GetPriorityGrouping]] | Get the priority grouping field from the NVIC Interrupt Controller. |
| [[HAL_NVIC_SetPendingIRQ]] | Set Pending bit of an external interrupt. |
| [[HAL_NVIC_SetPriority]] | Set the priority of an interrupt. |
| [[HAL_NVIC_SetPriorityGrouping]] | Set the priority grouping field (pre-emption priority and subpriority) using the required unlock sequence. |
| [[HAL_NVIC_SystemReset]] | Initiate a system reset request to reset the MCU. |
| [[HAL_SYSTICK_CLKSourceConfig]] | Configure the SysTick clock source. |
| [[HAL_SYSTICK_Callback]] | SYSTICK callback. |
| [[HAL_SYSTICK_Config]] | Initialize the System Timer with interrupt enabled and start the System Tick Timer (SysTick): Counter is in free running mode to generate periodic interrupts. |
| [[HAL_SYSTICK_IRQHandler]] | Handle SYSTICK interrupt request. |

## Related
- [[NVIC]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
