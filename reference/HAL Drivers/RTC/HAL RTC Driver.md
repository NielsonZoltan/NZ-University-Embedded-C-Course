---
tags: [reference, index, hal, module-rtc]
status: stub
gen: e130a45a3cb4
---
# HAL RTC Driver

ST's high-level **HAL** driver for RTC. Source files: `stm32l4xx_hal_rtc*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_RTCEx_AlarmBEventCallback]] | Alarm B callback. |
| [[HAL_RTCEx_BKUPRead]] | Read data from the specified RTC Backup data Register. |
| [[HAL_RTCEx_BKUPWrite]] | Write a data in a specified RTC Backup data register. |
| [[HAL_RTCEx_DeactivateCalibrationOutPut]] | Deactivate the Calibration Pinout (RTC_CALIB) Selection (1Hz or 512Hz). |
| [[HAL_RTCEx_DeactivateInternalTimeStamp]] | Deactivate Internal TimeStamp. |
| [[HAL_RTCEx_DeactivateRefClock]] | Disable the RTC reference clock detection. |
| [[HAL_RTCEx_DeactivateSSRU]] | Deactivate SSR Underflow. |
| [[HAL_RTCEx_DeactivateTamper]] | Deactivate Tamper. |
| [[HAL_RTCEx_DeactivateTimeStamp]] | Deactivate TimeStamp. |
| [[HAL_RTCEx_DeactivateWakeUpTimer]] | Deactivate wake up timer counter. |
| [[HAL_RTCEx_DisableBypassShadow]] | Disable the Bypass Shadow feature. |
| [[HAL_RTCEx_EnableBypassShadow]] | Enable the Bypass Shadow feature. |
| [[HAL_RTCEx_GetTimeStamp]] | Get the RTC TimeStamp value. |
| [[HAL_RTCEx_GetWakeUpTimer]] | Get wake up timer counter. |
| [[HAL_RTCEx_PollForAlarmBEvent]] | Handle Alarm B Polling request. |
| [[HAL_RTCEx_PollForTamper1Event]] | Handle Tamper 1 Polling. |
| [[HAL_RTCEx_PollForTamper2Event]] | Handle Tamper 2 Polling. |
| [[HAL_RTCEx_PollForTamper3Event]] | Handle Tamper 3 Polling. |
| [[HAL_RTCEx_PollForTimeStampEvent]] | Handle TimeStamp polling request. |
| [[HAL_RTCEx_PollForWakeUpTimerEvent]] | Handle Wake Up Timer Polling. |
| [[HAL_RTCEx_SSRUEventCallback]] | SSR underflow callback. |
| [[HAL_RTCEx_SSRUIRQHandler]] | Handle SSR underflow interrupt request. |
| [[HAL_RTCEx_SetCalibrationOutPut]] | Configure the Calibration Pinout (RTC_CALIB) Selection (1Hz or 512Hz). |
| [[HAL_RTCEx_SetInternalTimeStamp]] | Set Internal TimeStamp. |
| [[HAL_RTCEx_SetLowPowerCalib]] | Select the low power Calibration mode. |
| [[HAL_RTCEx_SetRefClock]] | Enable the RTC reference clock detection. |
| [[HAL_RTCEx_SetSSRU_IT]] | Set SSR Underflow detection with Interrupt. |
| [[HAL_RTCEx_SetSmoothCalib]] | Set the Smooth calibration parameters. |
| [[HAL_RTCEx_SetSynchroShift]] | Configure the Synchronization Shift Control Settings. |
| [[HAL_RTCEx_SetTamper]] | Set Tamper |
| [[HAL_RTCEx_SetTamper_IT]] | Set Tamper with interrupt. |
| [[HAL_RTCEx_SetTimeStamp]] | Set TimeStamp. |
| [[HAL_RTCEx_SetTimeStamp_IT]] | Set TimeStamp with Interrupt. |
| [[HAL_RTCEx_SetWakeUpTimer]] | Set wake up timer. |
| [[HAL_RTCEx_Tamper1EventCallback]] | Tamper 1 callback. |
| [[HAL_RTCEx_Tamper2EventCallback]] | Tamper 2 callback. |
| [[HAL_RTCEx_Tamper3EventCallback]] | Tamper 3 callback. |
| [[HAL_RTCEx_TimeStampEventCallback]] | TimeStamp callback. |
| [[HAL_RTCEx_WakeUpTimerEventCallback]] | Wake Up Timer callback. |
| [[HAL_RTCEx_WakeUpTimerIRQHandler]] | Handle Wake Up Timer interrupt request. |
| [[HAL_RTC_AlarmAEventCallback]] | Alarm A callback. |
| [[HAL_RTC_AlarmIRQHandler]] | Handle Alarm interrupt request. |
| [[HAL_RTC_DST_Add1Hour]] | Daylight Saving Time, Add one hour to the calendar in one single operation without going through the initialization procedure. |
| [[HAL_RTC_DST_ClearStoreOperation]] | Daylight Saving Time, Clear the store operation bit. |
| [[HAL_RTC_DST_ReadStoreOperation]] | Daylight Saving Time, Read the store operation bit. |
| [[HAL_RTC_DST_SetStoreOperation]] | Daylight Saving Time, Set the store operation bit. |
| [[HAL_RTC_DST_Sub1Hour]] | Daylight Saving Time, Subtract one hour from the calendar in one single operation without going through the initialization procedure. |
| [[HAL_RTC_DeInit]] | DeInitialize the RTC peripheral. |
| [[HAL_RTC_DeactivateAlarm]] | Deactivate the specified RTC Alarm. |
| [[HAL_RTC_GetAlarm]] | Get the RTC Alarm value and masks. |
| [[HAL_RTC_GetDate]] | Get RTC current date. |
| [[HAL_RTC_GetState]] | Return the RTC handle state. |
| [[HAL_RTC_GetTime]] | Get RTC current time. |
| [[HAL_RTC_Init]] | Initialize the RTC peripheral |
| [[HAL_RTC_MspDeInit]] | DeInitialize the RTC MSP. |
| [[HAL_RTC_MspInit]] | Initialize the RTC MSP. |
| [[HAL_RTC_PollForAlarmAEvent]] | Handle AlarmA Polling request. |
| [[HAL_RTC_RegisterCallback]] | Register a User RTC Callback To be used instead of the weak predefined callback |
| [[HAL_RTC_SetAlarm]] | Set the specified RTC Alarm. |
| [[HAL_RTC_SetAlarm_IT]] | Set the specified RTC Alarm with Interrupt. |
| [[HAL_RTC_SetDate]] | Set RTC current date. |
| [[HAL_RTC_SetTime]] | Set RTC current time. |
| [[HAL_RTC_UnRegisterCallback]] | Unregister an RTC Callback RTC callback is redirected to the weak predefined callback |
| [[HAL_RTC_WaitForSynchro]] | Wait until the RTC Time and Date registers (RTC_TR and RTC_DR) are synchronized with RTC APB clock. |

## Related
- [[Real-Time Clock]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
