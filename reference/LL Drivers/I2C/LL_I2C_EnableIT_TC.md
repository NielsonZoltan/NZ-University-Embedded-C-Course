---
tags: [reference, function, ll, module-i2c]
status: stub
gen: bbc386d7c5c9
---
# LL_I2C_EnableIT_TC

**Enable Transfer Complete interrupt.**

```c
void LL_I2C_EnableIT_TC(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- Any of these events will generate interrupt : Transfer Complete (TC) Transfer Complete Reload (TCR)

## Registers it touches
- [[I2C1_CR1.TCIE]] (`CR1` `TCIE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
