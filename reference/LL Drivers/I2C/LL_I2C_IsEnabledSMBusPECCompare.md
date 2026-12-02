---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 57440e832c64
---
# LL_I2C_IsEnabledSMBusPECCompare

**Check if the SMBus Packet Error byte internal comparison is requested or not.**

```c
uint32_t LL_I2C_IsEnabledSMBusPECCompare(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_CR2.PECBYTE]] (`CR2` `PECBYTE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
