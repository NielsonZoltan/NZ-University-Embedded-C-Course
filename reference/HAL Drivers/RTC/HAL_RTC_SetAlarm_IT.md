---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 1ba8ab58c9f4
---
# HAL_RTC_SetAlarm_IT

**Set the specified RTC Alarm with Interrupt.**

```c
HAL_StatusTypeDef HAL_RTC_SetAlarm_IT(RTC_HandleTypeDef *hrtc, RTC_AlarmTypeDef *sAlarm, uint32_t Format);
```

## Parameters
- `hrtc`: RTC handle
- `sAlarm`: Pointer to Alarm structure if Binary mode is RTC_BINARY_ONLY, 3 fields only are used sAlarm->AlarmTime.SubSeconds sAlarm->AlarmSubSecondMask sAlarm->BinaryAutoClr
- `Format`: Specifies the format of the entered parameters. if Binary mode is RTC_BINARY_ONLY, this parameter is not used else this parameter can be one of the following values RTC_FORMAT_BIN: Binary format RTC_FORMAT_BCD: BCD format

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
