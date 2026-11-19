---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e378a74fc877
---
# LL_RCC_MSI_GetCalibTrimming

**Get MSI Calibration trimming**

```c
uint32_t LL_RCC_MSI_GetCalibTrimming(void);
```

## Returns
Between 0 and 255

## Registers it touches
- [[RCC_ICSCR.MSITRIM]] (`ICSCR` `MSITRIM`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
