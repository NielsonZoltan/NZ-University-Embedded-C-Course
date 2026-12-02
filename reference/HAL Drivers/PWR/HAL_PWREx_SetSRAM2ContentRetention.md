---
tags: [reference, function, hal, module-pwr]
status: stub
gen: e2fe7f8214e7
---
# HAL_PWREx_SetSRAM2ContentRetention

**Enable SRAM2 content retention in Standby mode.**

```c
HAL_StatusTypeDef HAL_PWREx_SetSRAM2ContentRetention(uint32_t SRAM2Size);
```

## Parameters
- `SRAM2Size`: : specifies the SRAM2 size kept in Standby mode This parameter can be one of the following values: PWR_NO_SRAM2_RETENTION SRAM2 is powered off in Standby mode (SRAM2 content is lost) PWR_FULL_SRAM2_RETENTION Full SRAM2 is powered by the low-power regulator in Standby mode PWR_4KBYTES_SRAM2_RETENTION Only 4 Kbytes of SRAM2 is powered by the low-power regulator in Standby mode

## Returns
HAL Status

## Notes from ST
- PWR_4KBYTES_SRAM2_RETENTION parameter is not available on all devices

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
