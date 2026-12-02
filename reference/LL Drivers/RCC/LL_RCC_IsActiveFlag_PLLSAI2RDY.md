---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e569a90fb694
---
# LL_RCC_IsActiveFlag_PLLSAI2RDY

**Check if PLLSAI1 ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_PLLSAI2RDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CIFR]] (`CIFR` `PLLSAI2RDYF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
