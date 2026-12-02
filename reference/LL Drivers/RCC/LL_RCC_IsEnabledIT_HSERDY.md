---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 2bba629dbd54
---
# LL_RCC_IsEnabledIT_HSERDY

**Checks if HSE ready interrupt source is enabled or disabled.**

```c
uint32_t LL_RCC_IsEnabledIT_HSERDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIER.HSERDYIE]] (`CIER` `HSERDYIE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
