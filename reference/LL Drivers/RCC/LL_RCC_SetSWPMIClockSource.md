---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 52c4558ea309
---
# LL_RCC_SetSWPMIClockSource

**Configure SWPMI clock source**

```c
void LL_RCC_SetSWPMIClockSource(uint32_t SWPMIxSource);
```

## Parameters
- `SWPMIxSource`: This parameter can be one of the following values: LL_RCC_SWPMI1_CLKSOURCE_PCLK1 LL_RCC_SWPMI1_CLKSOURCE_HSI

## Returns
None

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `SWPMI1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
