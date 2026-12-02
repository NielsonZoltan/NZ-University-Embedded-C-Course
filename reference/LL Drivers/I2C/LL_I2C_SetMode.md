---
tags: [reference, function, ll, module-i2c]
status: stub
gen: bea36a46c55b
---
# LL_I2C_SetMode

**Configure peripheral mode.**

```c
void LL_I2C_SetMode(I2C_TypeDef *I2Cx, uint32_t PeripheralMode);
```

## Parameters
- `I2Cx`: I2C Instance.
- `PeripheralMode`: This parameter can be one of the following values: LL_I2C_MODE_I2C LL_I2C_MODE_SMBUS_HOST LL_I2C_MODE_SMBUS_DEVICE LL_I2C_MODE_SMBUS_DEVICE_ARP

## Returns
None

## Notes from ST
- The macro IS_SMBUS_ALL_INSTANCE(I2Cx) can be used to check whether or not SMBus feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_CR1.SMBDEN]] (`CR1` `SMBDEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
