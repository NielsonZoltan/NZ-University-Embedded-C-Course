---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 816e5b3fd570
---
# LL_RCC_LSE_IsCSSDetected

**Check if CSS on LSE failure Detection**

```c
uint32_t LL_RCC_LSE_IsCSSDetected(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_BDCR.LSECSSD]] (`BDCR` `LSECSSD`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
