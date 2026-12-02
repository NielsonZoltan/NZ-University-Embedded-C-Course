---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d5a6c972d474
---
# LL_I2C_EnableOwnAddress1

**Enable acknowledge on Own Address1 match address.**

```c
void LL_I2C_EnableOwnAddress1(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_OAR1.OA1EN]] (`OAR1` `OA1EN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
