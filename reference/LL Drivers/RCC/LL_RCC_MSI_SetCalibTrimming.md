---
tags: [reference, function, ll, module-rcc]
status: stub
gen: ec677b5ae98f
---
# LL_RCC_MSI_SetCalibTrimming

**Set MSI Calibration trimming**

```c
void LL_RCC_MSI_SetCalibTrimming(uint32_t Value);
```

## Parameters
- `Value`: Between Min_Data = 0 and Max_Data = 255

## Returns
None

## Notes from ST
- user-programmable trimming value that is added to the MSICAL

## Registers it touches
- [[RCC_ICSCR.MSITRIM]] (`ICSCR` `MSITRIM`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
