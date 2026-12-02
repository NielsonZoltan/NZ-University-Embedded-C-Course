---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 43c9dc915800
---
# LL_RTC_WAKEUP_GetAutoReload

**Get Wakeup auto-reload value**

```c
uint32_t LL_RTC_WAKEUP_GetAutoReload(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0xFFFF

## Registers it touches
- `RTC_WUTR` `WUT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
