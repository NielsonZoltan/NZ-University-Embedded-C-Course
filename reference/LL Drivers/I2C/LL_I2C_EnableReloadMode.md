---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 18d3ce280d37
---
# LL_I2C_EnableReloadMode

**Enable reload mode (master mode).**

```c
void LL_I2C_EnableReloadMode(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- The transfer is not completed after the NBYTES data transfer, NBYTES will be reloaded when TCR flag is set.

## Registers it touches
- [[I2C1_CR2.RELOAD]] (`CR2` `RELOAD`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
