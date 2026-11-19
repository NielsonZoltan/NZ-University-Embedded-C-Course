---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e6af1aa906e4
---
# LL_RCC_IsEnabledIT_LSECSS

**Checks if LSECSS interrupt source is enabled or disabled.**

```c
uint32_t LL_RCC_IsEnabledIT_LSECSS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIER.LSECSSIE]] (`CIER` `LSECSSIE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
