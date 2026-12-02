---
tags: [reference, function, ll, module-rcc]
status: stub
gen: d251500bc9c9
---
# LL_RCC_LSI_IsReady

**Check if LSI is Ready**

```c
uint32_t LL_RCC_LSI_IsReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CSR.LSIRDY]] (`CSR` `LSIRDY`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
