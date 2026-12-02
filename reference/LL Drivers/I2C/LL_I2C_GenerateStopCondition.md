---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 83417508a0f7
---
# LL_I2C_GenerateStopCondition

**Generate a STOP condition after the current byte transfer (master mode).**

```c
void LL_I2C_GenerateStopCondition(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_CR2.STOP]] (`CR2` `STOP`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
