---
tags: [reference, function, ll, module-adc]
status: stub
gen: 5e35c8954892
---
# LL_ADC_SetOverSamplingScope

**Set ADC oversampling scope: ADC groups regular and-or injected (availability of ADC group injected depends on STM32 series).**

```c
void LL_ADC_SetOverSamplingScope(ADC_TypeDef *ADCx, uint32_t OvsScope);
```

## Parameters
- `ADCx`: ADC instance
- `OvsScope`: This parameter can be one of the following values: LL_ADC_OVS_DISABLE LL_ADC_OVS_GRP_REGULAR_CONTINUED LL_ADC_OVS_GRP_REGULAR_RESUMED LL_ADC_OVS_GRP_INJECTED LL_ADC_OVS_GRP_INJ_REG_RESUMED

## Returns
None

## Notes from ST
- If both groups regular and injected are selected, specify behavior of ADC group injected interrupting group regular: when ADC group injected is triggered, the oversampling on ADC group regular is either temporary stopped and continued, or resumed from start (oversampler buffer reset).
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR2` `ROVSM`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
