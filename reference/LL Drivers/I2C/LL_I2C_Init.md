---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 9488cecce4d0
---
# LL_I2C_Init

**Initialize the I2C registers according to the specified parameters in I2C_InitStruct.**

```c
ErrorStatus LL_I2C_Init(I2C_TypeDef *I2Cx, const LL_I2C_InitTypeDef *I2C_InitStruct);
```

## Parameters
- `I2Cx`: I2C Instance.
- `I2C_InitStruct`: pointer to a @ref LL_I2C_InitTypeDef structure.

## Returns
An ErrorStatus enumeration value: - SUCCESS: I2C registers are initialized - ERROR: Not applicable

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.c`
