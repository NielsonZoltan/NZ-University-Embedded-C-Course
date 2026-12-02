---
tags: [reference, function, ll, module-i2c]
status: stub
gen: f22b0d2326f2
---
# LL_I2C_EnableOwnAddress2

**Enable acknowledge on Own Address2 match address.**

```c
void LL_I2C_EnableOwnAddress2(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_OAR2.OA2EN]] (`OAR2` `OA2EN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
