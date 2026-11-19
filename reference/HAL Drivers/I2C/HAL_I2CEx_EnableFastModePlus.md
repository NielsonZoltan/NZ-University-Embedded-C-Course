---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 711ee6017318
---
# HAL_I2CEx_EnableFastModePlus

**Enable the I2C fast mode plus driving capability.**

```c
void HAL_I2CEx_EnableFastModePlus(uint32_t ConfigFastModePlus);
```

## Parameters
- `ConfigFastModePlus`: Selects the pin. This parameter can be one of the @ref I2CEx_FastModePlus values

## Returns
None

## Notes from ST
- For I2C1, fast mode plus driving capability can be enabled on all selected I2C1 pins using I2C_FASTMODEPLUS_I2C1 parameter or independently on each one of the following pins PB6, PB7, PB8 and PB9.
- For remaining I2C1 pins (PA14, PA15...) fast mode plus driving capability can be enabled only by using I2C_FASTMODEPLUS_I2C1 parameter.
- For all I2C2 pins fast mode plus driving capability can be enabled only by using I2C_FASTMODEPLUS_I2C2 parameter.
- For all I2C3 pins fast mode plus driving capability can be enabled only by using I2C_FASTMODEPLUS_I2C3 parameter.
- For all I2C4 pins fast mode plus driving capability can be enabled only by using I2C_FASTMODEPLUS_I2C4 parameter.

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c_ex.c`
