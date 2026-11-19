---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 2482e73a5c4f
---
# LL_I2C_ClearFlag_TXE

**Clear Transmit data register empty flag (TXE).**

```c
void LL_I2C_ClearFlag_TXE(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- This bit can be clear by software in order to flush the transmit data register (TXDR).

## Registers it touches
- [[I2C1_ISR.TXE]] (`ISR` `TXE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
