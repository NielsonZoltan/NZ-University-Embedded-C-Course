---
tags: [reference, function, ll, module-crs]
status: stub
gen: ac03e54f9c0b
---
# LL_CRS_ConfigSynchronization

**Configure CRS for the synchronization**

```c
void LL_CRS_ConfigSynchronization(uint32_t HSI48CalibrationValue, uint32_t ErrorLimitValue, uint32_t ReloadValue, uint32_t Settings);
```

## Parameters
- `HSI48CalibrationValue`: a number between Min_Data = 0 and Max_Data = 127 for STM32L412/L422 or 63 otherwise
- `ErrorLimitValue`: a number between Min_Data = 0 and Max_Data = 0xFFFF
- `ReloadValue`: a number between Min_Data = 0 and Max_Data = 255
- `Settings`: This parameter can be a combination of the following values: LL_CRS_SYNC_DIV_1 or LL_CRS_SYNC_DIV_2 or LL_CRS_SYNC_DIV_4 or @ref LL_CRS_SYNC_DIV_8 or @ref LL_CRS_SYNC_DIV_16 or @ref LL_CRS_SYNC_DIV_32 or @ref LL_CRS_SYNC_DIV_64 or @ref LL_CRS_SYNC_DIV_128 LL_CRS_SYNC_SOURCE_GPIO or LL_CRS_SYNC_SOURCE_LSE or LL_CRS_SYNC_SOURCE_USB LL_CRS_SYNC_POLARITY_RISING or LL_CRS_SYNC_POLARITY_FALLING

## Returns
None

## Registers it touches
- [[CRS_CFGR.SYNCPOL]] (`CFGR` `SYNCPOL`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
