---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 8ea6af842ce3
---
# LL_I2C_GetMasterAddressingMode

**Get the Master addressing mode.**

```c
uint32_t LL_I2C_GetMasterAddressingMode(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[I2C1_CR2.ADD10]] (`CR2` `ADD10`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
