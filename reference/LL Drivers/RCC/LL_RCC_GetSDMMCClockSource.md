---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f62b7b23e705
---
# LL_RCC_GetSDMMCClockSource

**Get SDMMCx clock source**

```c
uint32_t LL_RCC_GetSDMMCClockSource(uint32_t SDMMCx);
```

## Parameters
- `SDMMCx`: This parameter can be one of the following values: LL_RCC_SDMMC1_CLKSOURCE

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR.CLK48SEL]] (`CCIPR` `CLK48SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
