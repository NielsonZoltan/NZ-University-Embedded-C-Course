---
tags: [reference, function, ll, module-i2c]
status: stub
gen: a4032db6145d
---
# LL_I2C_SetSMBusTimeoutAMode

**Set the SMBus Clock TimeoutA mode.**

```c
void LL_I2C_SetSMBusTimeoutAMode(I2C_TypeDef *I2Cx, uint32_t TimeoutAMode);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TimeoutAMode`: This parameter can be one of the following values: LL_I2C_SMBUS_TIMEOUTA_MODE_SCL_LOW LL_I2C_SMBUS_TIMEOUTA_MODE_SDA_SCL_HIGH

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.
- This bit can only be programmed when TimeoutA is disabled.

## Registers it touches
- [[I2C1_TIMEOUTR.TIDLE]] (`TIMEOUTR` `TIDLE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
