---
tags: [reference, function, hal, module-smbus]
status: stub
gen: e1742f32441a
---
# HAL_SMBUSEx_DisableFastModePlus

**Disable the SMBUS fast mode plus driving capability.**

```c
void HAL_SMBUSEx_DisableFastModePlus(uint32_t ConfigFastModePlus);
```

## Parameters
- `ConfigFastModePlus`: Selects the pin. This parameter can be one of the @ref SMBUSEx_FastModePlus values

## Returns
None

## Notes from ST
- For I2C1, fast mode plus driving capability can be disabled on all selected I2C1 pins using SMBUS_FASTMODEPLUS_I2C1 parameter or independently on each one of the following pins PB6, PB7, PB8 and PB9.
- For remaining I2C1 pins (PA14, PA15...) fast mode plus driving capability can be disabled only by using SMBUS_FASTMODEPLUS_I2C1 parameter.
- For all I2C2 pins fast mode plus driving capability can be disabled only by using SMBUS_FASTMODEPLUS_I2C2 parameter.
- For all I2C3 pins fast mode plus driving capability can be disabled only by using SMBUS_FASTMODEPLUS_I2C3 parameter.
- For all I2C4 pins fast mode plus driving capability can be disabled only by using SMBUS_FASTMODEPLUS_I2C4 parameter.

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus_ex.c`
