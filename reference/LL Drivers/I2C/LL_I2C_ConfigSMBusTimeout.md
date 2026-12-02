---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 322d4a1f948d
---
# LL_I2C_ConfigSMBusTimeout

**Configure the SMBus Clock Timeout.**

```c
void LL_I2C_ConfigSMBusTimeout(I2C_TypeDef *I2Cx, uint32_t TimeoutA, uint32_t TimeoutAMode, uint32_t TimeoutB);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TimeoutA`: This parameter must be a value between Min_Data=0 and Max_Data=0xFFF.
- `TimeoutAMode`: This parameter can be one of the following values: LL_I2C_SMBUS_TIMEOUTA_MODE_SCL_LOW LL_I2C_SMBUS_TIMEOUTA_MODE_SDA_SCL_HIGH
- `TimeoutB`: 

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.
- This configuration can only be programmed when associated Timeout is disabled (TimeoutA and/orTimeoutB).

## Registers it touches
- [[I2C1_TIMEOUTR.TIMEOUTB]] (`TIMEOUTR` `TIMEOUTB`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
