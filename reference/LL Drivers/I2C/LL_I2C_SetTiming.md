---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 19fd88c62b71
---
# LL_I2C_SetTiming

**Configure the SDA setup, hold time and the SCL high, low period.**

```c
void LL_I2C_SetTiming(I2C_TypeDef *I2Cx, uint32_t Timing);
```

## Parameters
- `I2Cx`: I2C Instance.
- `Timing`: This parameter must be a value between Min_Data=0 and Max_Data=0xFFFFFFFF.

## Returns
None

## Notes from ST
- This bit can only be programmed when the I2C is disabled (PE = 0).
- This parameter is computed with the STM32CubeMX Tool.

## Registers it touches
- [[I2C1_TIMINGR]] (`TIMINGR` `TIMINGR`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
