---
tags: [reference, function, ll, module-rcc]
status: stub
gen: cd686c53c765
---
# LL_RCC_HSI_GetCalibTrimming

**Get HSI Calibration trimming**

```c
uint32_t LL_RCC_HSI_GetCalibTrimming(void);
```

## Returns
Between Min_Data = 0 and Max_Data = 31 on STM32L43x/STM32L44x/STM32L47x/STM32L48x or between Min_Data = 0 and Max_Data = 127 on other devices

## Registers it touches
- [[RCC_ICSCR.HSITRIM]] (`ICSCR` `HSITRIM`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
