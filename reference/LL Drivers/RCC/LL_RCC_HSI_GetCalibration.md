---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 220333d87447
---
# LL_RCC_HSI_GetCalibration

**Get HSI Calibration value**

```c
uint32_t LL_RCC_HSI_GetCalibration(void);
```

## Returns
Between Min_Data = 0x00 and Max_Data = 0xFF

## Notes from ST
- When HSITRIM is written, HSICAL is updated with the sum of HSITRIM and the factory trim value

## Registers it touches
- [[RCC_ICSCR.HSICAL]] (`ICSCR` `HSICAL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
