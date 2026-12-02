---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 0e196c1f35b4
---
# LL_I2C_SetSMBusTimeoutA

**Configure the SMBus Clock TimeoutA (SCL low timeout or SCL and SDA high timeout depends on TimeoutA mode).**

```c
void LL_I2C_SetSMBusTimeoutA(I2C_TypeDef *I2Cx, uint32_t TimeoutA);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TimeoutA`: This parameter must be a value between Min_Data=0 and Max_Data=0xFFF.

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.
- These bits can only be programmed when TimeoutA is disabled.

## Registers it touches
- [[I2C1_TIMEOUTR.TIMEOUTA]] (`TIMEOUTR` `TIMEOUTA`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
