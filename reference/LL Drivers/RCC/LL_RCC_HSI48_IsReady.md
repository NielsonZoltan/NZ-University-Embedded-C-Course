---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 9c202a804685
---
# LL_RCC_HSI48_IsReady

**Check if HSI48 oscillator Ready**

```c
uint32_t LL_RCC_HSI48_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CRRCR.HSI48RDY]] (`CRRCR` `HSI48RDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
