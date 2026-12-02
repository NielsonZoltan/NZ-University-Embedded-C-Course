---
tags: [reference, function, ll, module-adc]
status: stub
gen: f38f16bcc75a
---
# LL_ADC_IsActiveFlag_JQOVF

**Get flag ADC group injected contexts queue overflow.**

```c
uint32_t LL_ADC_IsActiveFlag_JQOVF(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `ISR` `JQOVF`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
