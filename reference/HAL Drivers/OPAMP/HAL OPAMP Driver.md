---
tags: [reference, index, hal, module-opamp]
status: stub
gen: 0aaf5b1177ee
---
# HAL OPAMP Driver

ST's high-level **HAL** driver for OPAMP. Source files: `stm32l4xx_hal_opamp*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_OPAMPEx_SelfCalibrateAll]] | Run the self calibration of the 2 OPAMPs in parallel. |
| [[HAL_OPAMPEx_Unlock]] | Unlock the selected OPAMP configuration. |
| [[HAL_OPAMP_DeInit]] | DeInitialize the OPAMP peripheral. |
| [[HAL_OPAMP_GetState]] | Return the OPAMP handle state. |
| [[HAL_OPAMP_GetTrimOffset]] | Return the OPAMP factory trimming value. |
| [[HAL_OPAMP_Init]] | Initializes the OPAMP according to the specified parameters in the OPAMP_InitTypeDef and initialize the associated handle. |
| [[HAL_OPAMP_Lock]] | Lock the selected OPAMP configuration. |
| [[HAL_OPAMP_MspDeInit]] | DeInitialize OPAMP MSP. |
| [[HAL_OPAMP_MspInit]] | Initialize the OPAMP MSP. |
| [[HAL_OPAMP_RegisterCallback]] | Register a User OPAMP Callback To be used instead of the weak (overridden) predefined callback |
| [[HAL_OPAMP_SelfCalibrate]] | Run the self calibration of one OPAMP. |
| [[HAL_OPAMP_Start]] | Start the OPAMP. |
| [[HAL_OPAMP_Stop]] | Stop the OPAMP. |
| [[HAL_OPAMP_UnRegisterCallback]] | Unregister a User OPAMP Callback OPAMP Callback is redirected to the weak (overridden) predefined callback |

## Related
- [[Op-Amp Peripheral]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
