---
tags: [reference, function, ll, module-i2c]
status: stub
gen: b6517749c883
---
# LL_I2C_IsEnabledIT_NACK

**Check if Not acknowledge received interrupt is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledIT_NACK(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Registers it touches
- [[I2C1_CR1.NACKIE]] (`CR1` `NACKIE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
