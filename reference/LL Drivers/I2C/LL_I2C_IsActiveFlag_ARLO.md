---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 7bc2cc5a0577
---
# LL_I2C_IsActiveFlag_ARLO

**Indicate the status of Arbitration lost flag.**

```c
uint32_t LL_I2C_IsActiveFlag_ARLO(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When arbitration lost.

## Registers it touches
- [[I2C1_ISR.ARLO]] (`ISR` `ARLO`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
