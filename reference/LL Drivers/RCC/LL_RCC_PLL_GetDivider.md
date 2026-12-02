---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 32961d336a7a
---
# LL_RCC_PLL_GetDivider

**Get Division factor for the main PLL and other PLL**

```c
uint32_t LL_RCC_PLL_GetDivider(void);
```

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_PLLCFGR.PLLM]] (`PLLCFGR` `PLLM`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
