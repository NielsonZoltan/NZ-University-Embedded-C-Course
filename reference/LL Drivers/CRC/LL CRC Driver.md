---
tags: [reference, index, ll, module-crc]
status: stub
gen: a888b1287c5e
---
# LL CRC Driver

ST's thin, register-level **LL** (low-layer) driver for CRC. Source files: `stm32l4xx_ll_crc*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_CRC_DeInit]] | De-initialize CRC registers (Registers restored to their default values). |
| [[LL_CRC_FeedData16]] | Write given 16-bit data to the CRC calculator |
| [[LL_CRC_FeedData32]] | Write given 32-bit data to the CRC calculator |
| [[LL_CRC_FeedData8]] | Write given 8-bit data to the CRC calculator |
| [[LL_CRC_GetInitialData]] | Return current Initial CRC value. |
| [[LL_CRC_GetInputDataReverseMode]] | Return type of reversal for input data bit order |
| [[LL_CRC_GetOutputDataReverseMode]] | Return type of reversal of the bit order of the Output data |
| [[LL_CRC_GetPolynomialCoef]] | Return current Programmable polynomial value |
| [[LL_CRC_GetPolynomialSize]] | Return size of the polynomial. |
| [[LL_CRC_ReadData16]] | Return current CRC calculation result. 16 bits value is returned. |
| [[LL_CRC_ReadData32]] | Return current CRC calculation result. 32 bits value is returned. |
| [[LL_CRC_ReadData7]] | Return current CRC calculation result. 7 bits value is returned. |
| [[LL_CRC_ReadData8]] | Return current CRC calculation result. 8 bits value is returned. |
| [[LL_CRC_Read_IDR]] | Return data stored in the Independent Data(IDR) register. |
| [[LL_CRC_ResetCRCCalculationUnit]] | Reset the CRC calculation unit. |
| [[LL_CRC_SetInitialData]] | Initialize the Programmable initial CRC value. |
| [[LL_CRC_SetInputDataReverseMode]] | Configure the reversal of the bit order of the input data |
| [[LL_CRC_SetOutputDataReverseMode]] | Configure the reversal of the bit order of the Output data |
| [[LL_CRC_SetPolynomialCoef]] | Initialize the Programmable polynomial value (coefficients of the polynomial to be used for CRC calculation). |
| [[LL_CRC_SetPolynomialSize]] | Configure size of the polynomial. |
| [[LL_CRC_Write_IDR]] | Store data in the Independent Data(IDR) register. |

## Related
- [[CRC Peripheral]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
