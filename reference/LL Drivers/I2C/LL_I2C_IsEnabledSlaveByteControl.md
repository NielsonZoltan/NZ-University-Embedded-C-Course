---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 19a0e92aef12
---
# LL_I2C_IsEnabledSlaveByteControl

**Check if hardware byte control in slave mode is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledSlaveByteControl(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Registers it touches
- [[I2C1_CR1.SBC]] (`CR1` `SBC`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
