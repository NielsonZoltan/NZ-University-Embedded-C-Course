---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d6e18ec67487
---
# LL_I2C_IsEnabledSMBusAlert

**Check if SMBus alert (Host or Device mode) is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledSMBusAlert(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_CR1.ALERTEN]] (`CR1` `ALERTEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
