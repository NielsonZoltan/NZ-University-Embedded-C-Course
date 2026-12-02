---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 235ec70df2c9
---
# LL_I2C_DeInit

**De-initialize the I2C registers to their default reset values.**

```c
ErrorStatus LL_I2C_DeInit(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
An ErrorStatus enumeration value: - SUCCESS: I2C registers are de-initialized - ERROR: I2C registers are not de-initialized

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.c`
