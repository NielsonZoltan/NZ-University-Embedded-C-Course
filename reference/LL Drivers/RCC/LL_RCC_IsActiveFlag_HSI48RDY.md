---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 062523782dc7
---
# LL_RCC_IsActiveFlag_HSI48RDY

**Check if HSI48 ready interrupt occurred or not**

```c
uint32_t LL_RCC_IsActiveFlag_HSI48RDY(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `CIR` `HSI48RDYF`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
