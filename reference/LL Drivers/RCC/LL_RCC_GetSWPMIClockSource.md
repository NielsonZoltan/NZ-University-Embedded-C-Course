---
tags: [reference, function, ll, module-rcc]
status: stub
gen: b4039ab49858
---
# LL_RCC_GetSWPMIClockSource

**Get SWPMIx clock source**

```c
uint32_t LL_RCC_GetSWPMIClockSource(uint32_t SPWMIx);
```

## Parameters
- `SPWMIx`: This parameter can be one of the following values: LL_RCC_SWPMI1_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `SWPMI1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
