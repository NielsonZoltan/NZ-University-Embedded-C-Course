---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 9749f72946cd
---
# LL_I2C_DisableSMBusAlert

**Disable SMBus alert (Host or Device mode)**

```c
void LL_I2C_DisableSMBusAlert(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.
- SMBus Device mode: - SMBus Alert pin is not drived (can be used as a standard GPIO) and Alert Response Address Header acknowledge is disabled. SMBus Host mode: - SMBus Alert pin management is not supported.

## Registers it touches
- [[I2C1_CR1.ALERTEN]] (`CR1` `ALERTEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
