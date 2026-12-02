---
tags: [reference, function, ll, module-rcc]
status: stub
gen: dd42abdbabd9
---
# LL_RCC_SetSDMMCClockSource

**Configure SDMMC1 clock source**

```c
void LL_RCC_SetSDMMCClockSource(uint32_t SDMMCxSource);
```

## Parameters
- `SDMMCxSource`: This parameter can be one of the following values: LL_RCC_SDMMC1_CLKSOURCE_NONE (*) LL_RCC_SDMMC1_CLKSOURCE_HSI48 (*) LL_RCC_SDMMC1_CLKSOURCE_PLLSAI1 (*) LL_RCC_SDMMC1_CLKSOURCE_PLL LL_RCC_SDMMC1_CLKSOURCE_MSI (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR.CLK48SEL]] (`CCIPR` `CLK48SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
