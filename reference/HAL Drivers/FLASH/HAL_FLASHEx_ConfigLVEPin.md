---
tags: [reference, function, hal, module-flash]
status: stub
gen: b6b2c08ec159
---
# HAL_FLASHEx_ConfigLVEPin

**Configuration of the LVE pin of the Flash (managed by power controller or forced to low in order to use an external SMPS)**

```c
HAL_StatusTypeDef HAL_FLASHEx_ConfigLVEPin(uint32_t ConfigLVE);
```

## Parameters
- `ConfigLVE`: Configuration of the LVE pin, This parameter can be one of the following values: FLASH_LVE_PIN_CTRL: LVE FLASH pin controlled by power controller FLASH_LVE_PIN_FORCED: LVE FLASH pin enforced to low (external SMPS used)

## Returns
HAL Status

## Notes from ST
- Before enforcing the LVE pin to low, the SOC should be in low voltage range 2 and the voltage VDD12 should be higher than 1.08V and SMPS is ON.

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash_ex.c`
