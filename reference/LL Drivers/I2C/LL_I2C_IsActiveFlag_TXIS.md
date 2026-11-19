---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 526aa22c6129
---
# LL_I2C_IsActiveFlag_TXIS

**Indicate the status of Transmit interrupt flag.**

```c
uint32_t LL_I2C_IsActiveFlag_TXIS(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: When next data is written in Transmit data register. SET: When Transmit data register is empty.

## Registers it touches
- [[I2C1_ISR.TXIS]] (`ISR` `TXIS`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
