---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 78b9a0502118
---
# HAL_RTC_RegisterCallback

**Register a User RTC Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_RTC_RegisterCallback(RTC_HandleTypeDef *hrtc, HAL_RTC_CallbackIDTypeDef CallbackID, pRTC_CallbackTypeDef pCallback);
```

## Parameters
- `hrtc`: RTC handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_RTC_ALARM_A_EVENT_CB_ID Alarm A Event Callback ID HAL_RTC_ALARM_B_EVENT_CB_ID Alarm B Event Callback ID HAL_RTC_TIMESTAMP_EVENT_CB_ID TimeStamp Event Callback ID HAL_RTC_WAKEUPTIMER_EVENT_CB_ID WakeUp Timer Event Callback ID #if defined (STM32L4P5xx) || defined (STM32L4Q5xx) HAL_RTC_SSRU_EVENT_CB_ID SSRU Callback ID #endif HAL_RTC_TAMPER1_EVENT_CB_ID Tamper 1 Callback ID HAL_RTC_TAMPER2_EVENT_CB_ID Tamper 2 Callback ID HAL_RTC_TAMPER3_EVENT_CB_ID Tamper 3 Callback ID HAL_RTC_MSPINIT_CB_ID Msp Init callback ID HAL_RTC_MSPDEINIT_CB_ID Msp DeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
