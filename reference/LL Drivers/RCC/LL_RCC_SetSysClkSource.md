---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 39e86421e34f
---
# LL_RCC_SetSysClkSource

**Configure the system clock source**

```c
void LL_RCC_SetSysClkSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_SYS_CLKSOURCE_MSI LL_RCC_SYS_CLKSOURCE_HSI LL_RCC_SYS_CLKSOURCE_HSE LL_RCC_SYS_CLKSOURCE_PLL

## Returns
None

## Registers it touches
- [[RCC_CFGR.SW]] (`CFGR` `SW`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
