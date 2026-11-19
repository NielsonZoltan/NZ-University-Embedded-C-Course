---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c176c1f47853
---
# LL_RCC_GetDFSDMClockFreq

**Return DFSDMx clock frequency**

```c
uint32_t LL_RCC_GetDFSDMClockFreq(uint32_t DFSDMxSource);
```

## Parameters
- `DFSDMxSource`: This parameter can be one of the following values: LL_RCC_DFSDM1_CLKSOURCE

## Returns
DFSDM clock frequency (in Hz)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
