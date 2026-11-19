---
tags: [reference, function, ll, module-i2c]
status: stub
gen: ecc740a027bf
---
# LL_I2C_GetTransferDirection

**Indicate the value of transfer direction (slave mode).**

```c
uint32_t LL_I2C_GetTransferDirection(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Returned value can be one of the following values:

## Notes from ST
- RESET: Write transfer, Slave enters in receiver mode. SET: Read transfer, Slave enters in transmitter mode.

## Registers it touches
- [[I2C1_ISR.DIR]] (`ISR` `DIR`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
