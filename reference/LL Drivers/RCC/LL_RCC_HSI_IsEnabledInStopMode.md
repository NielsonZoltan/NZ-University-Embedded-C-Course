---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 87b5a5aa91b2
---
# LL_RCC_HSI_IsEnabledInStopMode

**Check if HSI is enabled in stop mode**

```c
uint32_t LL_RCC_HSI_IsEnabledInStopMode(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR.HSIKERON]] (`CR` `HSIKERON`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
