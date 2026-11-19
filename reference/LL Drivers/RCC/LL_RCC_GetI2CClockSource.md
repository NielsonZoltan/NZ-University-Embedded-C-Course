---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 21d4bbc4afbe
---
# LL_RCC_GetI2CClockSource

**Get I2Cx clock source**

```c
uint32_t LL_RCC_GetI2CClockSource(uint32_t I2Cx);
```

## Parameters
- `I2Cx`: This parameter can be one of the following values: LL_RCC_I2C1_CLKSOURCE LL_RCC_I2C2_CLKSOURCE (*) LL_RCC_I2C3_CLKSOURCE LL_RCC_I2C4_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `I2CxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
