---
tags: [reference, function, ll, module-i2c]
status: stub
gen: c3e5e94fc5ba
---
# LL_I2C_EnableSMBusPECCompare

**Enable internal comparison of the SMBus Packet Error byte (transmission or reception mode).**

```c
void LL_I2C_EnableSMBusPECCompare(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.
- This feature is cleared by hardware when the PEC byte is transferred, or when a STOP condition or an Address Matched is received. This bit has no effect when RELOAD bit is set. This bit has no effect in device mode when SBC bit is not set.

## Registers it touches
- [[I2C1_CR2.PECBYTE]] (`CR2` `PECBYTE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
