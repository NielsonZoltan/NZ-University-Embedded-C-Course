---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d9e77ba620a0
---
# LL_RTC_CAL_GetMinus

**Get Calibration minus**

```c
uint32_t LL_RTC_CAL_GetMinus(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x00 and Max_Data= 0x1FF

## Registers it touches
- `RTC_CALR` `CALM`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
