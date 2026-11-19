---
tags: [reference, index, hal, module-comp]
status: stub
gen: abff5df01dcb
---
# HAL COMP Driver

ST's high-level **HAL** driver for COMP. Source files: `stm32l4xx_hal_comp*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_COMP_DeInit]] | DeInitialize the COMP peripheral. |
| [[HAL_COMP_GetError]] | Return the COMP error code. |
| [[HAL_COMP_GetOutputLevel]] | Return the output level (high or low) of the selected comparator. The output level depends on the selected polarity. If the polarity is not inverted: - Comparator output is low when the input plus is at a lower voltage than the input minus - Comparator output is high when the input plus is at a higher voltage than the input minus If the polarity is inverted: - Comparator output is high when the input plus is at a lower voltage than the input minus - Comparator output is low when the input plus is at a higher voltage than the input minus |
| [[HAL_COMP_GetState]] | Return the COMP handle state. |
| [[HAL_COMP_IRQHandler]] | Comparator IRQ handler. |
| [[HAL_COMP_Init]] | Initialize the COMP according to the specified parameters in the COMP_InitTypeDef and initialize the associated handle. |
| [[HAL_COMP_Lock]] | Lock the selected comparator configuration. |
| [[HAL_COMP_MspDeInit]] | DeInitialize the COMP MSP. |
| [[HAL_COMP_MspInit]] | Initialize the COMP MSP. |
| [[HAL_COMP_RegisterCallback]] | Register a User COMP Callback To be used instead of the weak predefined callback |
| [[HAL_COMP_Start]] | Start the comparator. |
| [[HAL_COMP_Stop]] | Stop the comparator. |
| [[HAL_COMP_TriggerCallback]] | Comparator trigger callback. |
| [[HAL_COMP_UnRegisterCallback]] | Unregister a COMP Callback COMP callback is redirected to the weak predefined callback |

## Related
- [[Analog Comparator]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
