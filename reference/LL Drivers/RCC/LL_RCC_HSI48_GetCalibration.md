---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 4d88443e2364
---
# LL_RCC_HSI48_GetCalibration

**Get HSI48 Calibration value**

```c
uint32_t LL_RCC_HSI48_GetCalibration(void);
```

## Returns
Between Min_Data = 0x00 and Max_Data = 0x1FF

## Registers it touches
- [[RCC_CRRCR.HSI48CAL]] (`CRRCR` `HSI48CAL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
