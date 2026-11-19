---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 4fdfa0dbf3a9
---
# LL_RCC_PLL_IsReady

**Check if PLL Ready**

```c
uint32_t LL_RCC_PLL_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR.PLLRDY]] (`CR` `PLLRDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
