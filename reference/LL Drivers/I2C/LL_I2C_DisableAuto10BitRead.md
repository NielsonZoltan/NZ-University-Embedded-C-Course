---
tags: [reference, function, ll, module-i2c]
status: stub
gen: f643eb20f255
---
# LL_I2C_DisableAuto10BitRead

**Disable automatic RESTART Read request condition for 10bit address header (master mode).**

```c
void LL_I2C_DisableAuto10BitRead(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- The master only sends the first 7 bits of 10bit address in Read direction.

## Registers it touches
- [[I2C1_CR2.HEAD10R]] (`CR2` `HEAD10R`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
