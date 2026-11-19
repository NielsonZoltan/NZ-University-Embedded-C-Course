---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 06a2d76f414d
---
# LL_RCC_LSE_IsReady

**Check if LSE oscillator Ready**

```c
uint32_t LL_RCC_LSE_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_BDCR.LSERDY]] (`BDCR` `LSERDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
