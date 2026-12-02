---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 2e026c34da98
---
# LL_I2C_IsEnabledReloadMode

**Check if reload mode is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledReloadMode(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Registers it touches
- [[I2C1_CR2.RELOAD]] (`CR2` `RELOAD`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
