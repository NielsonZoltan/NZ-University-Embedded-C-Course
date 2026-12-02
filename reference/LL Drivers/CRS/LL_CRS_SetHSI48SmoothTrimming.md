---
tags: [reference, function, ll, module-crs]
status: stub
gen: af38d294f4e8
---
# LL_CRS_SetHSI48SmoothTrimming

**Set HSI48 oscillator smooth trimming**

```c
void LL_CRS_SetHSI48SmoothTrimming(uint32_t Value);
```

## Parameters
- `Value`: a number between Min_Data = 0 and Max_Data = 127 for STM32L412/L422 or 63 otherwise

## Returns
None

## Notes from ST
- When the AUTOTRIMEN bit is set, this field is controlled by hardware and is read-only
- Default value can be set thanks to @ref LL_CRS_HSI48CALIBRATION_DEFAULT

## Registers it touches
- [[CRS_CR.TRIM]] (`CR` `TRIM`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
