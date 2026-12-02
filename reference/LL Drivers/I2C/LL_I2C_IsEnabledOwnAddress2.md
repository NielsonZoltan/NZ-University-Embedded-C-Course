---
tags: [reference, function, ll, module-i2c]
status: stub
gen: de5d70b5b5ca
---
# LL_I2C_IsEnabledOwnAddress2

**Check if Own Address1 acknowledge is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledOwnAddress2(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Registers it touches
- [[I2C1_OAR2.OA2EN]] (`OAR2` `OA2EN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
