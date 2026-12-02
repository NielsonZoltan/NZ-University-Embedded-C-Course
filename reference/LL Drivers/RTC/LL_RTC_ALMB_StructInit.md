---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 028039e75cf4
---
# LL_RTC_ALMB_StructInit

**Set each @ref LL_RTC_AlarmTypeDef of ALARMA field to default value (Time = 00h:00mn:00sec / Day = 1st day of the month/Mask = all fields are masked).**

```c
void LL_RTC_ALMB_StructInit(LL_RTC_AlarmTypeDef *RTC_AlarmStruct);
```

## Parameters
- `RTC_AlarmStruct`: pointer to a @ref LL_RTC_AlarmTypeDef structure which will be initialized.

## Returns
None

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
