---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c464abde3362
---
# LL_RCC_GetSAIClockFreq

**Return SAIx clock frequency**

```c
uint32_t LL_RCC_GetSAIClockFreq(uint32_t SAIxSource);
```

## Parameters
- `SAIxSource`: This parameter can be one of the following values: LL_RCC_SAI1_CLKSOURCE LL_RCC_SAI2_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
SAI clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that PLL is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
