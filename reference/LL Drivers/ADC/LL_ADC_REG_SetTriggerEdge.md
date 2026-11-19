---
tags: [reference, function, ll, module-adc]
status: stub
gen: 58fb42e33e8a
---
# LL_ADC_REG_SetTriggerEdge

**Set ADC group regular conversion trigger polarity.**

```c
void LL_ADC_REG_SetTriggerEdge(ADC_TypeDef *ADCx, uint32_t ExternalTriggerEdge);
```

## Parameters
- `ADCx`: ADC instance
- `ExternalTriggerEdge`: This parameter can be one of the following values: LL_ADC_REG_TRIG_EXT_RISING LL_ADC_REG_TRIG_EXT_FALLING LL_ADC_REG_TRIG_EXT_RISINGFALLING

## Returns
None

## Notes from ST
- Applicable only for trigger source set to external trigger.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on group regular.

## Registers it touches
- `CFGR` `EXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
