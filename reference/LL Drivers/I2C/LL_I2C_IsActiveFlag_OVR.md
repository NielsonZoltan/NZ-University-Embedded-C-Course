---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 1f3c98696b11
---
# LL_I2C_IsActiveFlag_OVR

**Indicate the status of Overrun/Underrun flag (slave mode).**

```c
uint32_t LL_I2C_IsActiveFlag_OVR(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
State of bit (1 or 0).

## Notes from ST
- RESET: Clear default value. SET: When an overrun/underrun error occurs (Clock Stretching Disabled).

## Registers it touches
- [[I2C1_ISR.OVR]] (`ISR` `OVR`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
