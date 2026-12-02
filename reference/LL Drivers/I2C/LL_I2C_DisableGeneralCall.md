---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 60d1c79f7713
---
# LL_I2C_DisableGeneralCall

**Disable General Call.**

```c
void LL_I2C_DisableGeneralCall(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- When disabled the Address 0x00 is NACKed.

## Registers it touches
- [[I2C1_CR1.GCEN]] (`CR1` `GCEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
