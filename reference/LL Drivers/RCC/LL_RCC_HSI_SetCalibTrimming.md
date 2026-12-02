---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 48dfaefc8735
---
# LL_RCC_HSI_SetCalibTrimming

**Set HSI Calibration trimming**

```c
void LL_RCC_HSI_SetCalibTrimming(uint32_t Value);
```

## Parameters
- `Value`: Between Min_Data = 0 and Max_Data = 31 on STM32L43x/STM32L44x/STM32L47x/STM32L48x or between Min_Data = 0 and Max_Data = 127 on other devices

## Returns
None

## Notes from ST
- user-programmable trimming value that is added to the HSICAL
- Default value is 16 on STM32L43x/STM32L44x/STM32L47x/STM32L48x or 64 on other devices, which, when added to the HSICAL value, should trim the HSI to 16 MHz +/- 1 %

## Registers it touches
- [[RCC_ICSCR.HSITRIM]] (`ICSCR` `HSITRIM`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
