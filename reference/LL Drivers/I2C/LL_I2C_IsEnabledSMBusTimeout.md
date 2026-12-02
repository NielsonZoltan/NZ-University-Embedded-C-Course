---
tags: [reference, function, ll, module-i2c]
status: stub
gen: c63df7f30aba
---
# LL_I2C_IsEnabledSMBusTimeout

**Check if the SMBus Clock Timeout is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledSMBusTimeout(const I2C_TypeDef *I2Cx, uint32_t ClockTimeout);
```

## Parameters
- `I2Cx`: I2C Instance.
- `ClockTimeout`: This parameter can be one of the following values: LL_I2C_SMBUS_TIMEOUTA LL_I2C_SMBUS_TIMEOUTB LL_I2C_SMBUS_ALL_TIMEOUT

## Returns
State of bit (1 or 0).

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_TIMEOUTR.TEXTEN]] (`TIMEOUTR` `TEXTEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
