---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 723f8eccdfc8
---
# LL_RCC_SetLTDCClockSource

**Configure LTDC Clock Source**

```c
void LL_RCC_SetLTDCClockSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_LTDC_CLKSOURCE_PLLSAI2R_DIV2 LL_RCC_LTDC_CLKSOURCE_PLLSAI2R_DIV4 LL_RCC_LTDC_CLKSOURCE_PLLSAI2R_DIV8 LL_RCC_LTDC_CLKSOURCE_PLLSAI2R_DIV16

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `PLLSAI2DIVR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
