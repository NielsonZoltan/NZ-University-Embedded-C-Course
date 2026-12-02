---
tags: [reference, function, hal, module-rcc]
status: stub
gen: f422ff2c0a6c
---
# HAL_RCCEx_EnableLSCO

**Select the Low Speed clock source to output on LSCO pin (PA2).**

```c
void HAL_RCCEx_EnableLSCO(uint32_t LSCOSource);
```

## Parameters
- `LSCOSource`: specifies the Low Speed clock source to output. This parameter can be one of the following values: RCC_LSCOSOURCE_LSI LSI clock selected as LSCO source RCC_LSCOSOURCE_LSE LSE clock selected as LSCO source

## Returns
None

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
