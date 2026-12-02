---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c23b19856aeb
---
# LL_RCC_GetOCTOSPIClockSource

**Get OCTOSPI clock source**

```c
uint32_t LL_RCC_GetOCTOSPIClockSource(uint32_t OCTOSPIx);
```

## Parameters
- `OCTOSPIx`: This parameter can be one of the following values: LL_RCC_OCTOSPI_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `OSPISEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
