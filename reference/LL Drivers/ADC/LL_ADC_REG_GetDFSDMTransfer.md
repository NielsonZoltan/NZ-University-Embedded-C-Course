---
tags: [reference, function, ll, module-adc]
status: stub
gen: 5538f1ac0db7
---
# LL_ADC_REG_GetDFSDMTransfer

**Get ADC group regular conversion data transfer to DFSDM.**

```c
uint32_t LL_ADC_REG_GetDFSDMTransfer(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CFGR` `DFSDMCFG`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
