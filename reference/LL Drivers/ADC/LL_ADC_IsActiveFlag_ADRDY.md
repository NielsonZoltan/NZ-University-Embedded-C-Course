---
tags: [reference, function, ll, module-adc]
status: stub
gen: 3bf2528a1485
---
# LL_ADC_IsActiveFlag_ADRDY

**Get flag ADC ready.**

```c
uint32_t LL_ADC_IsActiveFlag_ADRDY(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Notes from ST
- On this STM32 series, flag LL_ADC_FLAG_ADRDY is raised when the ADC is enabled and when conversion clock is active. (not only core clock: this ADC has a dual clock domain)

## Registers it touches
- `ISR` `ADRDY`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
