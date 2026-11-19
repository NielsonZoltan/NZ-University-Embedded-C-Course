---
tags: [reference, function, ll, module-adc]
status: stub
gen: fadfe848cb87
---
# LL_ADC_INJ_IsTriggerSourceSWStart

**Get ADC group injected conversion trigger source internal (SW start) or external**

```c
uint32_t LL_ADC_INJ_IsTriggerSourceSWStart(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Value "0" if trigger source external trigger Value "1" if trigger source SW start.

## Notes from ST
- In case of group injected trigger source set to external trigger, to determine which peripheral is selected as external trigger, use function @ref LL_ADC_INJ_GetTriggerSource.

## Registers it touches
- `JSQR` `JEXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
