---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 0ec1c3d8532d
---
# LL_I2C_IsEnabledWakeUpFromStop

**Check if Wakeup from STOP is enabled or disabled.**

```c
uint32_t LL_I2C_IsEnabledWakeUpFromStop(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- The macro IS_I2C_WAKEUP_FROMSTOP_INSTANCE(I2Cx) can be used to check whether or not WakeUpFromStop feature is supported by the I2Cx Instance.

## Registers it touches
- [[I2C1_CR1.WUPEN]] (`CR1` `WUPEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
