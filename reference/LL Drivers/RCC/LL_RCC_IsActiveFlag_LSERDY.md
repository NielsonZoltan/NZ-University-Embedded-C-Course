---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 708b0a5b48d4
---
# LL_RCC_IsActiveFlag_LSERDY

**Check if LSE ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_LSERDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR.LSERDYF]] (`CIFR` `LSERDYF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
