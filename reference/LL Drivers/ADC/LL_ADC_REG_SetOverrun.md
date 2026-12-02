---
tags: [reference, function, ll, module-adc]
status: stub
gen: fe6621b06b42
---
# LL_ADC_REG_SetOverrun

**Set ADC group regular behavior in case of overrun: data preserved or overwritten.**

```c
void LL_ADC_REG_SetOverrun(ADC_TypeDef *ADCx, uint32_t Overrun);
```

## Parameters
- `ADCx`: ADC instance
- `Overrun`: This parameter can be one of the following values: LL_ADC_REG_OVR_DATA_PRESERVED LL_ADC_REG_OVR_DATA_OVERWRITTEN

## Returns
None

## Notes from ST
- Compatibility with devices without feature overrun: other devices without this feature have a behavior equivalent to data overwritten. The default setting of overrun is data preserved. Therefore, for compatibility with all devices, parameter overrun should be set to data overwritten.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on group regular.

## Registers it touches
- `CFGR` `OVRMOD`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
