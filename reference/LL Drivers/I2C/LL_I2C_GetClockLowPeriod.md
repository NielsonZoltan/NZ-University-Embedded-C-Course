---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 5416055dee54
---
# LL_I2C_GetClockLowPeriod

**Get the SCL low period setting.**

```c
uint32_t LL_I2C_GetClockLowPeriod(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Value between Min_Data=0x00 and Max_Data=0xFF

## Registers it touches
- [[I2C1_TIMINGR.SCLL]] (`TIMINGR` `SCLL`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
