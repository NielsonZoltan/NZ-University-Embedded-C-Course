---
tags: [reference, function, ll, module-i2c]
status: stub
gen: b69641f4e47a
---
# LL_I2C_EnableIT_TX

**Enable TXIS interrupt.**

```c
void LL_I2C_EnableIT_TX(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_CR1.TXIE]] (`CR1` `TXIE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
