---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 5a657402623c
---
# LL_I2C_EnableWakeUpFromStop

**Enable Wakeup from STOP.**

```c
void LL_I2C_EnableWakeUpFromStop(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- The macro IS_I2C_WAKEUP_FROMSTOP_INSTANCE(I2Cx) can be used to check whether or not WakeUpFromStop feature is supported by the I2Cx Instance.
- This bit can only be programmed when Digital Filter is disabled.

## Registers it touches
- [[I2C1_CR1.WUPEN]] (`CR1` `WUPEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
