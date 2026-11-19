---
tags: [reference, function, ll, module-i2c]
status: stub
gen: cf754801b253
---
# LL_I2C_EnableIT_ADDR

**Enable Address match interrupt (slave mode only).**

```c
void LL_I2C_EnableIT_ADDR(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_CR1.ADDRIE]] (`CR1` `ADDRIE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
