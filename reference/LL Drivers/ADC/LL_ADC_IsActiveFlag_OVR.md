---
tags: [reference, function, ll, module-adc]
status: stub
gen: 651637fdc679
---
# LL_ADC_IsActiveFlag_OVR

**Get flag ADC group regular overrun.**

```c
uint32_t LL_ADC_IsActiveFlag_OVR(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `ISR` `OVR`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
