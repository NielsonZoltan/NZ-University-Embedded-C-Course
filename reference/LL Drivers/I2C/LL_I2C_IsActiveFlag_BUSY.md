---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 66d245eb76e3
---
# LL_I2C_IsActiveFlag_BUSY

**Indicate the status of Bus Busy flag.**

```c
uint32_t LL_I2C_IsActiveFlag_BUSY(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When a Start condition is detected.

## Registers it touches
- [[I2C1_ISR.BUSY]] (`ISR` `BUSY`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
