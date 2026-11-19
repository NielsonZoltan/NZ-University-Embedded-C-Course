---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 5b8f53fb678c
---
# LL_RCC_IsActiveFlag_PLLRDY

**Check if PLL ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_PLLRDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR.PLLRDYF]] (`CIFR` `PLLRDYF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
