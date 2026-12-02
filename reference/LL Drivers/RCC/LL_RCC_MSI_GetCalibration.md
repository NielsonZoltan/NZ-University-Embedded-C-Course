---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 329cce148806
---
# LL_RCC_MSI_GetCalibration

**Get MSI Calibration value**

```c
uint32_t LL_RCC_MSI_GetCalibration(void);
```

## Returns
Between Min_Data = 0 and Max_Data = 255

## Notes from ST
- When MSITRIM is written, MSICAL is updated with the sum of MSITRIM and the factory trim value

## Registers it touches
- [[RCC_ICSCR.MSICAL]] (`ICSCR` `MSICAL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
