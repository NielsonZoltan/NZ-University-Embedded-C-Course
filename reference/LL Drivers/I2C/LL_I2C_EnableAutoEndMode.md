---
tags: [reference, function, ll, module-i2c]
status: stub
gen: e59774ac92d5
---
# LL_I2C_EnableAutoEndMode

**Enable automatic STOP condition generation (master mode).**

```c
void LL_I2C_EnableAutoEndMode(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- Automatic end mode : a STOP condition is automatically sent when NBYTES data are transferred. This bit has no effect in slave mode or when RELOAD bit is set.

## Registers it touches
- [[I2C1_CR2.AUTOEND]] (`CR2` `AUTOEND`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
