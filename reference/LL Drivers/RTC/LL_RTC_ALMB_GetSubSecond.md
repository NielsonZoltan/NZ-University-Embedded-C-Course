---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 9d3dded226b7
---
# LL_RTC_ALMB_GetSubSecond

**Get Alarm B Sub seconds value**

```c
uint32_t LL_RTC_ALMB_GetSubSecond(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
If binary mode is none, Value between Min_Data=0x0 and Max_Data=0x7FFF else Value between Min_Data=0x0 and Max_Data=0xFFFFFFFF

## Registers it touches
- `RTC_ALRMBBINR` `SS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
