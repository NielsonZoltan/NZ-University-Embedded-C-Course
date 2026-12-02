---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d84901f5bca1
---
# LL_I2C_GetTimingPrescaler

**Get the Timing Prescaler setting.**

```c
uint32_t LL_I2C_GetTimingPrescaler(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Value between Min_Data=0x0 and Max_Data=0xF

## Registers it touches
- [[I2C1_TIMINGR.PRESC]] (`TIMINGR` `PRESC`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
