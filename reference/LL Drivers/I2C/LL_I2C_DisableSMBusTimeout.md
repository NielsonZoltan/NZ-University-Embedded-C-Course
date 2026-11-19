---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 58e9ede5e9d7
---
# LL_I2C_DisableSMBusTimeout

**Disable the SMBus Clock Timeout.**

```c
void LL_I2C_DisableSMBusTimeout(I2C_TypeDef *I2Cx, uint32_t ClockTimeout);
```

## Parameters
- `I2Cx`: I2C Instance.
- `ClockTimeout`: This parameter can be one of the following values: LL_I2C_SMBUS_TIMEOUTA LL_I2C_SMBUS_TIMEOUTB LL_I2C_SMBUS_ALL_TIMEOUT

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_TIMEOUTR.TEXTEN]] (`TIMEOUTR` `TEXTEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
