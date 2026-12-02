---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f77748bf83ef
---
# LL_RCC_SetI2CClockSource

**Configure I2Cx clock source**

```c
void LL_RCC_SetI2CClockSource(uint32_t I2CxSource);
```

## Parameters
- `I2CxSource`: This parameter can be one of the following values: LL_RCC_I2C1_CLKSOURCE_PCLK1 LL_RCC_I2C1_CLKSOURCE_SYSCLK LL_RCC_I2C1_CLKSOURCE_HSI LL_RCC_I2C2_CLKSOURCE_PCLK1 (*) LL_RCC_I2C2_CLKSOURCE_SYSCLK (*) LL_RCC_I2C2_CLKSOURCE_HSI (*) LL_RCC_I2C3_CLKSOURCE_PCLK1 LL_RCC_I2C3_CLKSOURCE_SYSCLK LL_RCC_I2C3_CLKSOURCE_HSI LL_RCC_I2C4_CLKSOURCE_PCLK1 (*) LL_RCC_I2C4_CLKSOURCE_SYSCLK (*) LL_RCC_I2C4_CLKSOURCE_HSI (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `I2CxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
