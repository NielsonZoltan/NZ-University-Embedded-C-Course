---
tags: [reference, index, ll, module-rng]
status: stub
gen: f65cd8ceeb0a
---
# LL RNG Driver

ST's thin, register-level **LL** (low-layer) driver for RNG. Source files: `stm32l4xx_ll_rng*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_RNG_ClearFlag_CEIS]] | Clear Clock Error interrupt Status (CEIS) Flag |
| [[LL_RNG_ClearFlag_SEIS]] | Clear Seed Error interrupt Status (SEIS) Flag |
| [[LL_RNG_ConfigLock]] | Enable RNG Config Lock |
| [[LL_RNG_DeInit]] | De-initialize RNG registers (Registers restored to their default values). |
| [[LL_RNG_Disable]] | Disable Random Number Generation |
| [[LL_RNG_DisableClkErrorDetect]] | Disable RNG Clock Error Detection |
| [[LL_RNG_DisableCondReset]] | Reset RNG Conditioning Soft Reset bit |
| [[LL_RNG_DisableIT]] | Disable Random Number Generator Interrupt (applies for either Seed error, Clock Error or Data ready interrupts) |
| [[LL_RNG_DisableNistCompliance]] | Disable NIST Compliance |
| [[LL_RNG_Enable]] | Enable Random Number Generation |
| [[LL_RNG_EnableClkErrorDetect]] | Enable Clock Error Detection |
| [[LL_RNG_EnableCondReset]] | Set RNG Conditioning Soft Reset bit |
| [[LL_RNG_EnableIT]] | Enable Random Number Generator Interrupt (applies for either Seed error, Clock Error or Data ready interrupts) |
| [[LL_RNG_EnableNistCompliance]] | Enable NIST Compliance |
| [[LL_RNG_GetClockDivider]] | Get RNG Clock divider factor |
| [[LL_RNG_GetConfig1]] | Get RNG Config1 Configuration field value |
| [[LL_RNG_GetConfig2]] | Get RNG Config2 Configuration field value |
| [[LL_RNG_GetConfig3]] | Get RNG Config3 Configuration field value |
| [[LL_RNG_GetHealthConfig]] | Get RNG Health Test Control |
| [[LL_RNG_Init]] | Initialize RNG registers according to the specified parameters in RNG_InitStruct. |
| [[LL_RNG_IsActiveFlag_CECS]] | Indicate if the Clock Error Current Status Flag is set or not |
| [[LL_RNG_IsActiveFlag_CEIS]] | Indicate if the Clock Error Interrupt Status Flag is set or not |
| [[LL_RNG_IsActiveFlag_DRDY]] | Indicate if the RNG Data ready Flag is set or not |
| [[LL_RNG_IsActiveFlag_SECS]] | Indicate if the Seed Error Current Status Flag is set or not |
| [[LL_RNG_IsActiveFlag_SEIS]] | Indicate if the Seed Error Interrupt Status Flag is set or not |
| [[LL_RNG_IsConfigLocked]] | Check if RNG Config Lock is enabled |
| [[LL_RNG_IsEnabled]] | Check if Random Number Generator is enabled |
| [[LL_RNG_IsEnabledClkErrorDetect]] | Check if RNG Clock Error Detection is enabled |
| [[LL_RNG_IsEnabledCondReset]] | Check if RNG Conditioning Soft Reset bit is set |
| [[LL_RNG_IsEnabledIT]] | Check if Random Number Generator Interrupt is enabled (applies for either Seed error, Clock Error or Data ready interrupts) |
| [[LL_RNG_IsEnabledNistCompliance]] | Check if NIST Compliance is enabled |
| [[LL_RNG_ReadRandData32]] | Return32-bit Random Number value |
| [[LL_RNG_SetClockDivider]] | Set RNG Clock divider factor |
| [[LL_RNG_SetConfig1]] | Set RNG Config1 Configuration field value |
| [[LL_RNG_SetConfig2]] | Set RNG Config2 Configuration field value |
| [[LL_RNG_SetConfig3]] | Set RNG Config3 Configuration field value |
| [[LL_RNG_SetHealthConfig]] | Set RNG Health Test Control |
| [[LL_RNG_StructInit]] | Set each @ref LL_RNG_InitTypeDef field to default value. |

## Related
- [[Random Number Generator]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
