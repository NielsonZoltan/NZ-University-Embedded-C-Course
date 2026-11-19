---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 4bd7eff6ca9b
---
# LL_I2C_IsActiveFlag_TCR

**Indicate the status of Transfer complete flag (master mode).**

```c
uint32_t LL_I2C_IsActiveFlag_TCR(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When RELOAD=1 and NBYTES date have been transferred.

## Registers it touches
- [[I2C1_ISR.TCR]] (`ISR` `TCR`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
