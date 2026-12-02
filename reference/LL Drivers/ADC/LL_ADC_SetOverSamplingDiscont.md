---
tags: [reference, function, ll, module-adc]
status: stub
gen: 276d5f953546
---
# LL_ADC_SetOverSamplingDiscont

**Set ADC oversampling discontinuous mode (triggered mode) on the selected ADC group.**

```c
void LL_ADC_SetOverSamplingDiscont(ADC_TypeDef *ADCx, uint32_t OverSamplingDiscont);
```

## Parameters
- `ADCx`: ADC instance
- `OverSamplingDiscont`: This parameter can be one of the following values: LL_ADC_OVS_REG_CONT LL_ADC_OVS_REG_DISCONT

## Returns
None

## Notes from ST
- Number of oversampled conversions are done either in: - continuous mode (all conversions of oversampling ratio are done from 1 trigger) - discontinuous mode (each conversion of oversampling ratio needs a trigger)
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on group regular.
- On this STM32 series, oversampling discontinuous mode (triggered mode) can be used only when oversampling is set on group regular only and in resumed mode.

## Registers it touches
- `CFGR2` `TROVS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
