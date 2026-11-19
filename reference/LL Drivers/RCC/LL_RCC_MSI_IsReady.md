---
tags: [reference, function, ll, module-rcc]
status: stub
gen: fd0344dd4f76
---
# LL_RCC_MSI_IsReady

**Check if MSI oscillator Ready**

```c
uint32_t LL_RCC_MSI_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR.MSIRDY]] (`CR` `MSIRDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
