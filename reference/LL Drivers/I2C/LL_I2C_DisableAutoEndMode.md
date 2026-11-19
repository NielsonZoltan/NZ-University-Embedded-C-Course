---
tags: [reference, function, ll, module-i2c]
status: stub
gen: c76ac92fc91d
---
# LL_I2C_DisableAutoEndMode

**Disable automatic STOP condition generation (master mode).**

```c
void LL_I2C_DisableAutoEndMode(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- Software end mode : TC flag is set when NBYTES data are transferre, stretching SCL low.

## Registers it touches
- [[I2C1_CR2.AUTOEND]] (`CR2` `AUTOEND`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
