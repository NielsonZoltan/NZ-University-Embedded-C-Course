---
tags: [reference, function, ll, module-adc]
status: stub
gen: 6a14ee589d6b
---
# LL_ADC_Init

**Initialize some features of ADC instance.**

```c
ErrorStatus LL_ADC_Init(ADC_TypeDef *ADCx, const LL_ADC_InitTypeDef *pADC_InitStruct);
```

## Parameters
- `ADCx`: ADC instance
- `pADC_InitStruct`: Pointer to a @ref LL_ADC_REG_InitTypeDef structure

## Returns
An ErrorStatus enumeration value: - SUCCESS: ADC registers are initialized - ERROR: ADC registers are not initialized

## Notes from ST
- These parameters have an impact on ADC scope: ADC instance. Affects both group regular and group injected (availability of ADC group injected depends on STM32 series). Refer to corresponding unitary functions into
- The setting of these parameters by function @ref LL_ADC_Init() is conditioned to ADC state: ADC instance must be disabled. This condition is applied to all ADC features, for efficiency and compatibility over all STM32 series. However, the different features can be set under different ADC state conditions (setting possible with ADC enabled without conversion on going, ADC enabled with conversion on going, ...) Each feature can be updated afterwards with a unitary function and potentially with ADC in a different state than disabled, refer to description of each function for setting conditioned to ADC state.
- After using this function, some other features must be configured using LL unitary functions. The minimum configuration remaining to be done is: - Set ADC group regular or group injected sequencer: map channel on the selected sequencer rank. Refer to function @ref LL_ADC_REG_SetSequencerRanks(). - Set ADC channel sampling time Refer to function LL_ADC_SetChannelSamplingTime();

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.c`
