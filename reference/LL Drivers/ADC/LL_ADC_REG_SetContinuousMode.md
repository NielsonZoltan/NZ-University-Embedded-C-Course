---
tags: [reference, function, ll, module-adc]
status: stub
gen: 1ab1fa078a4f
---
# LL_ADC_REG_SetContinuousMode

**Set ADC continuous conversion mode on ADC group regular.**

```c
void LL_ADC_REG_SetContinuousMode(ADC_TypeDef *ADCx, uint32_t Continuous);
```

## Parameters
- `ADCx`: ADC instance
- `Continuous`: This parameter can be one of the following values: LL_ADC_REG_CONV_SINGLE LL_ADC_REG_CONV_CONTINUOUS

## Returns
None

## Notes from ST
- Description of ADC continuous conversion mode: - single mode: one conversion per trigger - continuous mode: after the first trigger, following conversions launched successively automatically.
- It is not possible to enable both ADC group regular continuous mode and sequencer discontinuous mode.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on group regular.

## Registers it touches
- `CFGR` `CONT`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
