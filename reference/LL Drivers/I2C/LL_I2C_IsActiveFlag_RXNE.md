---
tags: [reference, function, ll, module-i2c]
status: stub
gen: c791301cd453
---
# LL_I2C_IsActiveFlag_RXNE

**Indicate the status of Receive data register not empty flag.**

```c
uint32_t LL_I2C_IsActiveFlag_RXNE(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: When Receive data register is read. SET: When the received data is copied in Receive data register.

## Registers it touches
- [[I2C1_ISR.RXNE]] (`ISR` `RXNE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
