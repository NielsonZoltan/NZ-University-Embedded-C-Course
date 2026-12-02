---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f56ed9ead2d5
---
# LL_RCC_SetAHBPrescaler

**Set AHB prescaler**

```c
void LL_RCC_SetAHBPrescaler(uint32_t Prescaler);
```

## Parameters
- `Prescaler`: This parameter can be one of the following values: LL_RCC_SYSCLK_DIV_1 LL_RCC_SYSCLK_DIV_2 LL_RCC_SYSCLK_DIV_4 LL_RCC_SYSCLK_DIV_8 LL_RCC_SYSCLK_DIV_16 LL_RCC_SYSCLK_DIV_64 LL_RCC_SYSCLK_DIV_128 LL_RCC_SYSCLK_DIV_256 LL_RCC_SYSCLK_DIV_512

## Returns
None

## Registers it touches
- [[RCC_CFGR.HPRE]] (`CFGR` `HPRE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
