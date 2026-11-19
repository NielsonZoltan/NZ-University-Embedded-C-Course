---
tags: [reference, function, ll, module-i2c]
status: stub
gen: be2914fb4f0d
---
# LL_I2C_SetSlaveAddr

**Configure the slave address for transfer (master mode).**

```c
void LL_I2C_SetSlaveAddr(I2C_TypeDef *I2Cx, uint32_t SlaveAddr);
```

## Parameters
- `I2Cx`: I2C Instance.
- `SlaveAddr`: This parameter must be a value between Min_Data=0x00 and Max_Data=0x3F.

## Returns
None

## Notes from ST
- Changing these bits when START bit is set is not allowed.

## Registers it touches
- [[I2C1_CR2.SADD]] (`CR2` `SADD`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
