---
tags: [reference, function, ll, module-rcc]
status: stub
gen: d39d5627bed8
---
# LL_RCC_HSI_IsReady

**Check if HSI clock is ready**

```c
uint32_t LL_RCC_HSI_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR.HSIRDY]] (`CR` `HSIRDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
