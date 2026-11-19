---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 49810b356233
---
# LL_RCC_GetLTDCClockSource

**Get LTDC Clock Source**

```c
uint32_t LL_RCC_GetLTDCClockSource(uint32_t LTDCx);
```

## Parameters
- `LTDCx`: This parameter can be one of the following values: LL_RCC_LTDC_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `PLLSAI2DIVR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
