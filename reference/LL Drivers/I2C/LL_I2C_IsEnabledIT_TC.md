---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 50823d2c0d24
---
# LL_I2C_IsEnabledIT_TC

**Check if Transfer Complete interrupt is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledIT_TC(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Registers it touches
- [[I2C1_CR1.TCIE]] (`CR1` `TCIE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
