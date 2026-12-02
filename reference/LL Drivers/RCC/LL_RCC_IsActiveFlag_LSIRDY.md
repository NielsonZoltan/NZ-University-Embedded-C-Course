---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 38daaa7a334f
---
# LL_RCC_IsActiveFlag_LSIRDY

**Check if LSI ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_LSIRDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR.LSIRDYF]] (`CIFR` `LSIRDYF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
