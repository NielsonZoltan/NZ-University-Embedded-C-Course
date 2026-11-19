---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 41f05cb9c9fc
---
# LL_RTC_WAKEUP_GetAutoClr

**Get Wakeup auto-clear value**

```c
uint32_t LL_RTC_WAKEUP_GetAutoClr(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0xFFFF

## Registers it touches
- `RTC_WUTR` `WUTOCLR`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
