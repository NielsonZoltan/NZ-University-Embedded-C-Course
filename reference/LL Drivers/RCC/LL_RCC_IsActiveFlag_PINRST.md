---
tags: [reference, function, ll, module-rcc]
status: stub
gen: d7a32c2e9dee
---
# LL_RCC_IsActiveFlag_PINRST

**Check if RCC flag Pin reset is set or not.**

```c
uint32_t LL_RCC_IsActiveFlag_PINRST(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CSR.PINRSTF]] (`CSR` `PINRSTF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
