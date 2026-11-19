---
tags: [reference, index, hal, module-adc]
status: stub
gen: a5299427c8bb
---
# HAL ADC Driver

ST's high-level **HAL** driver for ADC. Source files: `stm32l4xx_hal_adc*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_ADCEx_Calibration_GetValue]] | Get the calibration factor. |
| [[HAL_ADCEx_Calibration_SetValue]] | Set the calibration factor to overwrite automatic conversion result. ADC must be enabled and no conversion is ongoing. |
| [[HAL_ADCEx_Calibration_Start]] | Perform an ADC automatic self-calibration Calibration prerequisite: ADC must be disabled (execute this function before HAL_ADC_Start() or after HAL_ADC_Stop() ). |
| [[HAL_ADCEx_DisableInjectedQueue]] | Disable Injected Queue |
| [[HAL_ADCEx_DisableVoltageRegulator]] | Disable ADC voltage regulator. |
| [[HAL_ADCEx_EnableInjectedQueue]] | Enable Injected Queue |
| [[HAL_ADCEx_EndOfSamplingCallback]] | End Of Sampling callback in non-blocking mode. |
| [[HAL_ADCEx_EnterADCDeepPowerDownMode]] | Enter ADC deep-power-down mode |
| [[HAL_ADCEx_InjectedConfigChannel]] | Configure a channel to be assigned to ADC group injected. |
| [[HAL_ADCEx_InjectedConvCpltCallback]] | Injected conversion complete callback in non-blocking mode. |
| [[HAL_ADCEx_InjectedGetValue]] | Get ADC injected group conversion result. |
| [[HAL_ADCEx_InjectedPollForConversion]] | Wait for injected group conversion to be completed. |
| [[HAL_ADCEx_InjectedQueueOverflowCallback]] | Injected context queue overflow callback. |
| [[HAL_ADCEx_InjectedStart]] | Enable ADC, start conversion of injected group. |
| [[HAL_ADCEx_InjectedStart_IT]] | Enable ADC, start conversion of injected group with interruption. |
| [[HAL_ADCEx_InjectedStop]] | Stop conversion of injected channels. Disable ADC peripheral if no regular conversion is on going. |
| [[HAL_ADCEx_InjectedStop_IT]] | Stop conversion of injected channels, disable interruption of end-of-conversion. Disable ADC peripheral if no regular conversion is on going. |
| [[HAL_ADCEx_LevelOutOfWindow2Callback]] | Analog watchdog 2 callback in non-blocking mode. |
| [[HAL_ADCEx_LevelOutOfWindow3Callback]] | Analog watchdog 3 callback in non-blocking mode. |
| [[HAL_ADCEx_MultiModeConfigChannel]] | Enable ADC multimode and configure multimode parameters |
| [[HAL_ADCEx_MultiModeGetValue]] | Return the last ADC Master and Slave regular conversions results when in multimode configuration. |
| [[HAL_ADCEx_MultiModeStart_DMA]] | Enable ADC, start MultiMode conversion and transfer regular results through DMA. |
| [[HAL_ADCEx_MultiModeStop_DMA]] | Stop multimode ADC conversion, disable ADC DMA transfer, disable ADC peripheral. |
| [[HAL_ADCEx_RegularMultiModeStop_DMA]] | Stop DMA-based multimode ADC conversion, disable ADC DMA transfer, disable ADC peripheral if no injected conversion is on-going. |
| [[HAL_ADCEx_RegularStop]] | Stop ADC conversion of regular group (and injected channels in case of auto_injection mode), disable ADC peripheral if no conversion is on going on injected group. |
| [[HAL_ADCEx_RegularStop_DMA]] | Stop ADC conversion of regular group (and injected group in case of auto_injection mode), disable ADC DMA transfer, disable ADC peripheral if no conversion is on going on injected group. |
| [[HAL_ADCEx_RegularStop_IT]] | Stop ADC conversion of ADC groups regular and injected, disable interrution of end-of-conversion, disable ADC peripheral if no conversion is on going on injected group. |
| [[HAL_ADC_AnalogWDGConfig]] | Configure the analog watchdog. |
| [[HAL_ADC_ConfigChannel]] | Configure a channel to be assigned to ADC group regular. |
| [[HAL_ADC_ConvCpltCallback]] | Conversion complete callback in non-blocking mode. |
| [[HAL_ADC_ConvHalfCpltCallback]] | Conversion DMA half-transfer callback in non-blocking mode. |
| [[HAL_ADC_DeInit]] | Deinitialize the ADC peripheral registers to their default reset values, with deinitialization of the ADC MSP. |
| [[HAL_ADC_ErrorCallback]] | ADC error callback in non-blocking mode (ADC conversion with interruption or transfer by DMA). |
| [[HAL_ADC_GetError]] | Return the ADC error code. |
| [[HAL_ADC_GetState]] | Return the ADC handle state. |
| [[HAL_ADC_GetValue]] | Get ADC regular group conversion result. |
| [[HAL_ADC_IRQHandler]] | Handle ADC interrupt request. |
| [[HAL_ADC_Init]] | Initialize the ADC peripheral and regular group according to parameters specified in structure "ADC_InitTypeDef". |
| [[HAL_ADC_LevelOutOfWindowCallback]] | Analog watchdog 1 callback in non-blocking mode. |
| [[HAL_ADC_MspDeInit]] | DeInitialize the ADC MSP. |
| [[HAL_ADC_MspInit]] | Initialize the ADC MSP. |
| [[HAL_ADC_PollForConversion]] | Wait for regular group conversion to be completed. |
| [[HAL_ADC_PollForEvent]] | Poll for ADC event. |
| [[HAL_ADC_RegisterCallback]] | Register a User ADC Callback To be used instead of the weak predefined callback |
| [[HAL_ADC_Start]] | Enable ADC, start conversion of regular group. |
| [[HAL_ADC_Start_DMA]] | Enable ADC, start conversion of regular group and transfer result through DMA. |
| [[HAL_ADC_Start_IT]] | Enable ADC, start conversion of regular group with interruption. |
| [[HAL_ADC_Stop]] | Stop ADC conversion of regular group (and injected channels in case of auto_injection mode), disable ADC peripheral. |
| [[HAL_ADC_Stop_DMA]] | Stop ADC conversion of regular group (and injected group in case of auto_injection mode), disable ADC DMA transfer, disable ADC peripheral. |
| [[HAL_ADC_Stop_IT]] | Stop ADC conversion of regular group (and injected group in case of auto_injection mode), disable interrution of end-of-conversion, disable ADC peripheral. |
| [[HAL_ADC_UnRegisterCallback]] | Unregister a ADC Callback ADC callback is redirected to the weak predefined callback |

## Related
- [[ADC]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
