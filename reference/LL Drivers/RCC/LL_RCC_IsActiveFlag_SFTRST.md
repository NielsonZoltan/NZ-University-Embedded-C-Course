---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c962ba636f77
---
# LL_RCC_IsActiveFlag_SFTRST

**Check if RCC flag Software reset is set or not.**

```c
uint32_t LL_RCC_IsActiveFlag_SFTRST(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CSR.SFTRSTF]] (`CSR` `SFTRSTF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
