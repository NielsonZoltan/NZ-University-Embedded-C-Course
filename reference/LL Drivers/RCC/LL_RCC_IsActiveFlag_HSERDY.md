---
tags: [reference, function, ll, module-rcc]
status: stub
gen: bc448d0365f8
---
# LL_RCC_IsActiveFlag_HSERDY

**Check if HSE ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_HSERDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR.HSERDYF]] (`CIFR` `HSERDYF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
