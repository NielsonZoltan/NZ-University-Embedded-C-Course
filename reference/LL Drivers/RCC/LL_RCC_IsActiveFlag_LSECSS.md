---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 149d874f5cfa
---
# LL_RCC_IsActiveFlag_LSECSS

**Check if LSE Clock security system interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_LSECSS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR.LSECSSF]] (`CIFR` `LSECSSF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
