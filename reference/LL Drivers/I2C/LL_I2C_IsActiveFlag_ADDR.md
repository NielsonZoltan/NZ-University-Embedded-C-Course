---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 701abea551b3
---
# LL_I2C_IsActiveFlag_ADDR

**Indicate the status of Address matched flag (slave mode).**

```c
uint32_t LL_I2C_IsActiveFlag_ADDR(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When the received slave address matched with one of the enabled slave address.

## Registers it touches
- [[I2C1_ISR.ADDR]] (`ISR` `ADDR`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
