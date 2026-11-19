---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 25b8ab864076
---
# LL_RCC_SetSDMMCKernelClockSource

**Configure SDMMC1 kernel clock source**

```c
void LL_RCC_SetSDMMCKernelClockSource(uint32_t SDMMCxSource);
```

## Parameters
- `SDMMCxSource`: This parameter can be one of the following values: LL_RCC_SDMMC1_KERNELCLKSOURCE_48CLK (*) LL_RCC_SDMMC1_KERNELCLKSOURCE_PLLP (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `SDMMCSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
