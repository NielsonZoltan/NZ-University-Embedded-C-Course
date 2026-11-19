---
tags: [reference, index, ll, module-opamp]
status: stub
gen: 12f0c7d045a4
---
# LL OPAMP Driver

ST's thin, register-level **LL** (low-layer) driver for OPAMP. Source files: `stm32l4xx_ll_opamp*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_OPAMP_DeInit]] | De-initialize registers of the selected OPAMP instance to their default reset values. |
| [[LL_OPAMP_Disable]] | Disable OPAMP instance. |
| [[LL_OPAMP_Enable]] | Enable OPAMP instance. |
| [[LL_OPAMP_GetCalibrationSelection]] | Get OPAMP offset to calibrate the selected transistors differential pair NMOS or PMOS. |
| [[LL_OPAMP_GetCommonPowerRange]] | Get OPAMP power range. |
| [[LL_OPAMP_GetFunctionalMode]] | Get OPAMP functional mode from setting of internal connections. OPAMP operation in standalone, follower, ... |
| [[LL_OPAMP_GetInputInverting]] | Get OPAMP inverting input connection. |
| [[LL_OPAMP_GetInputNonInverting]] | Get OPAMP non-inverting input connection. |
| [[LL_OPAMP_GetMode]] | Get OPAMP mode calibration or functional. |
| [[LL_OPAMP_GetPGAGain]] | Get OPAMP PGA gain. |
| [[LL_OPAMP_GetPowerMode]] | Get OPAMP power mode. |
| [[LL_OPAMP_GetTrimmingMode]] | Get OPAMP trimming mode. |
| [[LL_OPAMP_GetTrimmingValue]] | Get OPAMP trimming factor for the selected transistors differential pair NMOS or PMOS, corresponding to the selected power mode. |
| [[LL_OPAMP_Init]] | Initialize some features of OPAMP instance. |
| [[LL_OPAMP_IsCalibrationOutputSet]] | Get OPAMP calibration result of toggling output. |
| [[LL_OPAMP_IsEnabled]] | Get OPAMP instance enable state (0: OPAMP is disabled, 1: OPAMP is enabled) |
| [[LL_OPAMP_SetCalibrationSelection]] | Set OPAMP offset to calibrate the selected transistors differential pair NMOS or PMOS. |
| [[LL_OPAMP_SetCommonPowerRange]] | Set OPAMP power range. |
| [[LL_OPAMP_SetFunctionalMode]] | Set OPAMP functional mode by setting internal connections. OPAMP operation in standalone, follower, ... |
| [[LL_OPAMP_SetInputInverting]] | Set OPAMP inverting input connection. |
| [[LL_OPAMP_SetInputNonInverting]] | Set OPAMP non-inverting input connection. |
| [[LL_OPAMP_SetMode]] | Set OPAMP mode calibration or functional. |
| [[LL_OPAMP_SetPGAGain]] | Set OPAMP PGA gain. |
| [[LL_OPAMP_SetPowerMode]] | Set OPAMP power mode. |
| [[LL_OPAMP_SetTrimmingMode]] | Set OPAMP trimming mode. |
| [[LL_OPAMP_SetTrimmingValue]] | Set OPAMP trimming factor for the selected transistors differential pair NMOS or PMOS, corresponding to the selected power mode. |
| [[LL_OPAMP_StructInit]] | Set each @ref LL_OPAMP_InitTypeDef field to default value. |

## Related
- [[Op-Amp Peripheral]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
