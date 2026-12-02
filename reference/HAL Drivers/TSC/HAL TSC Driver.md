---
tags: [reference, index, hal, module-tsc]
status: stub
gen: b3f761c07303
---
# HAL TSC Driver

ST's high-level **HAL** driver for TSC. Source files: `stm32l4xx_hal_tsc*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_TSC_ConvCpltCallback]] | Acquisition completed callback in non-blocking mode. |
| [[HAL_TSC_DeInit]] | Deinitialize the TSC peripheral registers to their default reset values. |
| [[HAL_TSC_ErrorCallback]] | Error callback in non-blocking mode. |
| [[HAL_TSC_GetState]] | Return the TSC handle state. |
| [[HAL_TSC_GroupGetStatus]] | Get the acquisition status for a group. |
| [[HAL_TSC_GroupGetValue]] | Get the acquisition measure for a group. |
| [[HAL_TSC_IOConfig]] | Configure TSC IOs. |
| [[HAL_TSC_IODischarge]] | Discharge TSC IOs. |
| [[HAL_TSC_IRQHandler]] | Handle TSC interrupt request. |
| [[HAL_TSC_Init]] | Initialize the TSC peripheral according to the specified parameters in the TSC_InitTypeDef structure and initialize the associated handle. |
| [[HAL_TSC_MspDeInit]] | DeInitialize the TSC MSP. |
| [[HAL_TSC_MspInit]] | Initialize the TSC MSP. |
| [[HAL_TSC_PollForAcquisition]] | Start acquisition and wait until completion. |
| [[HAL_TSC_RegisterCallback]] | Register a User TSC Callback To be used instead of the weak predefined callback |
| [[HAL_TSC_Start]] | Start the acquisition. |
| [[HAL_TSC_Start_IT]] | Start the acquisition in interrupt mode. |
| [[HAL_TSC_Stop]] | Stop the acquisition previously launched in polling mode. |
| [[HAL_TSC_Stop_IT]] | Stop the acquisition previously launched in interrupt mode. |
| [[HAL_TSC_UnRegisterCallback]] | Unregister an TSC Callback TSC callback is redirected to the weak predefined callback |

## Related
- [[Touch Sensing Controller]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
