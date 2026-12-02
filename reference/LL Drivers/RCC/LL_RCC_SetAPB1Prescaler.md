---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e4c97870516b
---
# LL_RCC_SetAPB1Prescaler

**Set APB1 prescaler**

```c
void LL_RCC_SetAPB1Prescaler(uint32_t Prescaler);
```

## Parameters
- `Prescaler`: This parameter can be one of the following values: LL_RCC_APB1_DIV_1 LL_RCC_APB1_DIV_2 LL_RCC_APB1_DIV_4 LL_RCC_APB1_DIV_8 LL_RCC_APB1_DIV_16

## Returns
None

## Registers it touches
- [[RCC_CFGR.PPRE1]] (`CFGR` `PPRE1`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
