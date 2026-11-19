---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 84e6f6ea229b
---
# LL_RCC_GetDFSDMAudioClockSource

**Get DFSDM Audio Clock Source**

```c
uint32_t LL_RCC_GetDFSDMAudioClockSource(uint32_t DFSDMx);
```

## Parameters
- `DFSDMx`: This parameter can be one of the following values: LL_RCC_DFSDM1_AUDIO_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `ADFSDM1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
