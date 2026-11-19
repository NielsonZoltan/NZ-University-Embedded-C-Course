---
tags: [reference, function, ll, module-adc]
status: stub
gen: e2f978cb4f07
---
# LL_ADC_IsDisableOngoing

**Get the selected ADC instance disable state.**

```c
uint32_t LL_ADC_IsDisableOngoing(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: no ADC disable command on going.

## Registers it touches
- `CR` `ADDIS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
