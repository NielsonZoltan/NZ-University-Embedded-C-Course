---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d19f26347685
---
# LL_I2C_GetSMBusPEC

**Get the SMBus Packet Error byte calculated.**

```c
uint32_t LL_I2C_GetSMBusPEC(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Value between Min_Data=0x00 and Max_Data=0xFF

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_PECR.PEC]] (`PECR` `PEC`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
