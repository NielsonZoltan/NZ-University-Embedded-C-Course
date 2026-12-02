---
tags: [reference, function, ll, module-i2c]
status: stub
gen: a50bb562f7fe
---
# LL_I2C_EnableGeneralCall

**Enable General Call.**

```c
void LL_I2C_EnableGeneralCall(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- When enabled the Address 0x00 is ACKed.

## Registers it touches
- [[I2C1_CR1.GCEN]] (`CR1` `GCEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
