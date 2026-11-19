---
tags: [reference, function, ll, module-adc]
status: stub
gen: d9c576d84e69
---
# LL_ADC_REG_GetTriggerSource

**Get ADC group regular conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line).**

```c
uint32_t LL_ADC_REG_GetTriggerSource(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- To determine whether group regular trigger source is internal (SW start) or external, without detail of which peripheral is selected as external trigger, (equivalent to "if(LL_ADC_REG_GetTriggerSource(ADC1) == LL_ADC_REG_TRIG_SOFTWARE)") use function @ref LL_ADC_REG_IsTriggerSourceSWStart.
- Availability of parameters of trigger sources from timer depends on timers availability on the selected device.

## Registers it touches
- `CFGR` `EXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
