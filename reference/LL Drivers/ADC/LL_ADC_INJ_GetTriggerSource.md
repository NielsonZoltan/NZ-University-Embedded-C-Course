---
tags: [reference, function, ll, module-adc]
status: stub
gen: 75ae7ce94749
---
# LL_ADC_INJ_GetTriggerSource

**Get ADC group injected conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line).**

```c
uint32_t LL_ADC_INJ_GetTriggerSource(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- To determine whether group injected trigger source is internal (SW start) or external, without detail of which peripheral is selected as external trigger, (equivalent to "if(LL_ADC_INJ_GetTriggerSource(ADC1) == LL_ADC_INJ_TRIG_SOFTWARE)") use function @ref LL_ADC_INJ_IsTriggerSourceSWStart.
- Availability of parameters of trigger sources from timer depends on timers availability on the selected device.

## Registers it touches
- `JSQR` `JEXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
