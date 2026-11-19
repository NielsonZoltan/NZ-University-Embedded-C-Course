---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 038b302b0573
---
# HAL_RTC_DeactivateAlarm

**Deactivate the specified RTC Alarm.**

```c
HAL_StatusTypeDef HAL_RTC_DeactivateAlarm(RTC_HandleTypeDef *hrtc, uint32_t Alarm);
```

## Parameters
- `hrtc`: RTC handle
- `Alarm`: Specifies the Alarm. This parameter can be one of the following values: RTC_ALARM_A: AlarmA RTC_ALARM_B: AlarmB

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
