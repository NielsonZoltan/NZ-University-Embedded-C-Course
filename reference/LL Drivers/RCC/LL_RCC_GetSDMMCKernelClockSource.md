---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 2c4660c76141
---
# LL_RCC_GetSDMMCKernelClockSource

**Get SDMMCx kernel clock source**

```c
uint32_t LL_RCC_GetSDMMCKernelClockSource(uint32_t SDMMCx);
```

## Parameters
- `SDMMCx`: This parameter can be one of the following values: LL_RCC_SDMMC1_KERNELCLKSOURCE

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `SDMMCSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
