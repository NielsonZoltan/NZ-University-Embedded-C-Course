---
tags: [reference, index, hal, module-crc]
status: stub
gen: 625d968e4ded
---
# HAL CRC Driver

ST's high-level **HAL** driver for CRC. Source files: `stm32l4xx_hal_crc*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_CRCEx_Input_Data_Reverse]] | Set the Reverse Input data mode. |
| [[HAL_CRCEx_Output_Data_Reverse]] | Set the Reverse Output data mode. |
| [[HAL_CRCEx_Polynomial_Set]] | Initialize the CRC polynomial if different from default one. |
| [[HAL_CRC_Accumulate]] | Compute the 7, 8, 16 or 32-bit CRC value of an 8, 16 or 32-bit data buffer starting with the previously computed CRC as initialization value. |
| [[HAL_CRC_Calculate]] | Compute the 7, 8, 16 or 32-bit CRC value of an 8, 16 or 32-bit data buffer starting with hcrc->Instance->INIT as initialization value. |
| [[HAL_CRC_DeInit]] | DeInitialize the CRC peripheral. |
| [[HAL_CRC_GetState]] | Return the CRC handle state. |
| [[HAL_CRC_Init]] | Initialize the CRC according to the specified parameters in the CRC_InitTypeDef and create the associated handle. |
| [[HAL_CRC_MspDeInit]] | DeInitialize the CRC MSP. |
| [[HAL_CRC_MspInit]] | Initializes the CRC MSP. |

## Related
- [[CRC Peripheral]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
