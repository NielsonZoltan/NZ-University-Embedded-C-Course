---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d693338ebe0e
---
# LL_I2C_GetSlaveAddr

**Get the slave address programmed for transfer.**

```c
uint32_t LL_I2C_GetSlaveAddr(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Value between Min_Data=0x0 and Max_Data=0x3F

## Registers it touches
- [[I2C1_CR2.SADD]] (`CR2` `SADD`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
