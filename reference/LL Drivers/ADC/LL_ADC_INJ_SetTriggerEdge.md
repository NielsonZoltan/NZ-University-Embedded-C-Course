---
tags: [reference, function, ll, module-adc]
status: stub
gen: 9af838fdc5b1
---
# LL_ADC_INJ_SetTriggerEdge

**Set ADC group injected conversion trigger polarity. Applicable only for trigger source set to external trigger.**

```c
void LL_ADC_INJ_SetTriggerEdge(ADC_TypeDef *ADCx, uint32_t ExternalTriggerEdge);
```

## Parameters
- `ADCx`: ADC instance
- `ExternalTriggerEdge`: This parameter can be one of the following values: LL_ADC_INJ_TRIG_EXT_RISING LL_ADC_INJ_TRIG_EXT_FALLING LL_ADC_INJ_TRIG_EXT_RISINGFALLING

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must not be disabled. Can be enabled with or without conversion on going on either groups regular or injected.

## Registers it touches
- `JSQR` `JEXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
