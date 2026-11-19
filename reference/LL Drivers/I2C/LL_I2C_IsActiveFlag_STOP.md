---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 570d7a55d58b
---
# LL_I2C_IsActiveFlag_STOP

**Indicate the status of Stop detection flag.**

```c
uint32_t LL_I2C_IsActiveFlag_STOP(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When a Stop condition is detected.

## Registers it touches
- [[I2C1_ISR.STOPF]] (`ISR` `STOPF`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
