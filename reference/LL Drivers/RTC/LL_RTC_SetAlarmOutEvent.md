---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 91830729cfd7
---
# LL_RTC_SetAlarmOutEvent

**Select the flag to be routed to RTC_ALARM output**

```c
void LL_RTC_SetAlarmOutEvent(RTC_TypeDef *RTCx, uint32_t AlarmOutput);
```

## Parameters
- `RTCx`: RTC Instance
- `AlarmOutput`: This parameter can be one of the following values: LL_RTC_ALARMOUT_DISABLE LL_RTC_ALARMOUT_ALMA LL_RTC_ALARMOUT_ALMB LL_RTC_ALARMOUT_WAKEUP

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `OSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
