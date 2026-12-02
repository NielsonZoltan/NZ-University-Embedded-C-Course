---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 739033f313ca
---
# LL_RCC_PLLSAI1_IsReady

**Check if PLLSAI1 Ready**

```c
uint32_t LL_RCC_PLLSAI1_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR]] (`CR` `PLLSAI1RDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
