---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 705fe8411f6f
---
# LL_RCC_GetI2CClockFreq

**Return I2Cx clock frequency**

```c
uint32_t LL_RCC_GetI2CClockFreq(uint32_t I2CxSource);
```

## Parameters
- `I2CxSource`: This parameter can be one of the following values: LL_RCC_I2C1_CLKSOURCE LL_RCC_I2C2_CLKSOURCE (*) LL_RCC_I2C3_CLKSOURCE LL_RCC_I2C4_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
I2C clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that HSI oscillator is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
