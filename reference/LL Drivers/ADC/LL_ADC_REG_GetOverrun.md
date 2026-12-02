---
tags: [reference, function, ll, module-adc]
status: stub
gen: cad98ac850bd
---
# LL_ADC_REG_GetOverrun

**Get ADC group regular behavior in case of overrun: data preserved or overwritten.**

```c
uint32_t LL_ADC_REG_GetOverrun(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CFGR` `OVRMOD`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
