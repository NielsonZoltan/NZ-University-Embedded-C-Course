---
tags: [reference, index, ll, module-rtc]
status: stub
gen: 4ac68c54a889
---
# LL RTC Driver

ST's thin, register-level **LL** (low-layer) driver for RTC. Source files: `stm32l4xx_ll_rtc*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_RTC_ALMA_ConfigTime]] | Set Alarm A Time (hour, minute and second) in BCD format |
| [[LL_RTC_ALMA_Disable]] | Disable Alarm A |
| [[LL_RTC_ALMA_DisableWeekday]] | Disable AlarmA Week day selection (DU[3:0] represents the date ) |
| [[LL_RTC_ALMA_Enable]] | Enable Alarm A |
| [[LL_RTC_ALMA_EnableWeekday]] | Enable AlarmA Week day selection (DU[3:0] represents the week day. DT[1:0] is do not care) |
| [[LL_RTC_ALMA_GetBinAutoClr]] | Get Alarm A Binary mode auto clear |
| [[LL_RTC_ALMA_GetDay]] | Get ALARM A Day in BCD format |
| [[LL_RTC_ALMA_GetHour]] | Get ALARM A Hours in BCD format |
| [[LL_RTC_ALMA_GetMask]] | Get the Alarm A masks. |
| [[LL_RTC_ALMA_GetMinute]] | Get ALARM A Minutes in BCD format |
| [[LL_RTC_ALMA_GetSecond]] | Get ALARM A Seconds in BCD format |
| [[LL_RTC_ALMA_GetSubSecond]] | Get Alarm A Sub seconds value |
| [[LL_RTC_ALMA_GetSubSecondMask]] | Get Alarm A Mask the most-significant bits starting at this bit |
| [[LL_RTC_ALMA_GetTime]] | Get Alarm B Time (hour, minute and second) in BCD format |
| [[LL_RTC_ALMA_GetTimeFormat]] | Get Alarm A time format (AM or PM notation) |
| [[LL_RTC_ALMA_GetWeekDay]] | Get ALARM A Weekday |
| [[LL_RTC_ALMA_Init]] | Set the RTC Alarm A. |
| [[LL_RTC_ALMA_SetBinAutoClr]] | Set Alarm A Binary mode auto clear |
| [[LL_RTC_ALMA_SetDay]] | Set ALARM A Day in BCD format |
| [[LL_RTC_ALMA_SetHour]] | Set ALARM A Hours in BCD format |
| [[LL_RTC_ALMA_SetMask]] | Specify the Alarm A masks. |
| [[LL_RTC_ALMA_SetMinute]] | Set ALARM A Minutes in BCD format |
| [[LL_RTC_ALMA_SetSecond]] | Set ALARM A Seconds in BCD format |
| [[LL_RTC_ALMA_SetSubSecond]] | Set Alarm A Sub seconds value |
| [[LL_RTC_ALMA_SetSubSecondMask]] | Set Alarm A Mask the most-significant bits starting at this bit |
| [[LL_RTC_ALMA_SetTimeFormat]] | Set Alarm A time format (AM/24-hour or PM notation) |
| [[LL_RTC_ALMA_SetWeekDay]] | Set ALARM A Weekday |
| [[LL_RTC_ALMA_StructInit]] | Set each @ref LL_RTC_AlarmTypeDef of ALARMA field to default value (Time = 00h:00mn:00sec / Day = 1st day of the month/Mask = all fields are masked). |
| [[LL_RTC_ALMB_ConfigTime]] | Set Alarm B Time (hour, minute and second) in BCD format |
| [[LL_RTC_ALMB_Disable]] | Disable Alarm B |
| [[LL_RTC_ALMB_DisableWeekday]] | Disable AlarmB Week day selection (DU[3:0] represents the date ) |
| [[LL_RTC_ALMB_Enable]] | Enable Alarm B |
| [[LL_RTC_ALMB_EnableWeekday]] | Enable AlarmB Week day selection (DU[3:0] represents the week day. DT[1:0] is do not care) |
| [[LL_RTC_ALMB_GetBinAutoClr]] | Get Alarm B Binary mode auto clear |
| [[LL_RTC_ALMB_GetDay]] | Get ALARM B Day in BCD format |
| [[LL_RTC_ALMB_GetHour]] | Get ALARM B Hours in BCD format |
| [[LL_RTC_ALMB_GetMask]] | Get the Alarm B masks. |
| [[LL_RTC_ALMB_GetMinute]] | Get ALARM B Minutes in BCD format |
| [[LL_RTC_ALMB_GetSecond]] | Get ALARM B Seconds in BCD format |
| [[LL_RTC_ALMB_GetSubSecond]] | Get Alarm B Sub seconds value |
| [[LL_RTC_ALMB_GetSubSecondMask]] | Get Alarm B Mask the most-significant bits starting at this bit |
| [[LL_RTC_ALMB_GetTime]] | Get Alarm B Time (hour, minute and second) in BCD format |
| [[LL_RTC_ALMB_GetTimeFormat]] | Get ALARM B time format (AM or PM notation) |
| [[LL_RTC_ALMB_GetWeekDay]] | Get ALARM B Weekday |
| [[LL_RTC_ALMB_Init]] | Set the RTC Alarm B. |
| [[LL_RTC_ALMB_SetBinAutoClr]] | Set Alarm B Binary mode auto clear |
| [[LL_RTC_ALMB_SetDay]] | Set ALARM B Day in BCD format |
| [[LL_RTC_ALMB_SetHour]] | Set ALARM B Hours in BCD format |
| [[LL_RTC_ALMB_SetMask]] | Specify the Alarm B masks. |
| [[LL_RTC_ALMB_SetMinute]] | Set ALARM B Minutes in BCD format |
| [[LL_RTC_ALMB_SetSecond]] | Set ALARM B Seconds in BCD format |
| [[LL_RTC_ALMB_SetSubSecond]] | Set Alarm B Sub seconds value |
| [[LL_RTC_ALMB_SetSubSecondMask]] | Set Alarm B Mask the most-significant bits starting at this bit |
| [[LL_RTC_ALMB_SetTimeFormat]] | Set ALARM B time format (AM/24-hour or PM notation) |
| [[LL_RTC_ALMB_SetWeekDay]] | Set ALARM B Weekday |
| [[LL_RTC_ALMB_StructInit]] | Set each @ref LL_RTC_AlarmTypeDef of ALARMA field to default value (Time = 00h:00mn:00sec / Day = 1st day of the month/Mask = all fields are masked). |
| [[LL_RTC_BAK_GetRegister]] | Reads data from the specified RTC Backup data Register. |
| [[LL_RTC_BAK_SetRegister]] | Writes a data in a specified RTC Backup data register. |
| [[LL_RTC_BKP_GetRegister]] | Reads data from the specified RTC Backup data Register. |
| [[LL_RTC_BKP_SetRegister]] | Writes a data in a specified Backup data register. |
| [[LL_RTC_CAL_GetMinus]] | Get Calibration minus |
| [[LL_RTC_CAL_GetOutputFreq]] | Get Calibration output frequency (1 Hz or 512 Hz) |
| [[LL_RTC_CAL_GetPeriod]] | Get the calibration cycle period |
| [[LL_RTC_CAL_IsPulseInserted]] | Check if one RTCCLK has been inserted or not every 2exp11 pulses (frequency increased by 488.5 ppm) |
| [[LL_RTC_CAL_LowPower_Disable]] | Disable Calibration Low Power |
| [[LL_RTC_CAL_LowPower_Enable]] | Enable Calibration Low Power |
| [[LL_RTC_CAL_LowPower_IsEnabled]] | Check if Calibration Low Power is enabled or not |
| [[LL_RTC_CAL_SetMinus]] | Set Calibration minus |
| [[LL_RTC_CAL_SetOutputFreq]] | Set Calibration output frequency (1 Hz or 512 Hz) |
| [[LL_RTC_CAL_SetPeriod]] | Set the calibration cycle period |
| [[LL_RTC_CAL_SetPulse]] | Insert or not One RTCCLK pulse every 2exp11 pulses (frequency increased by 488.5 ppm) |
| [[LL_RTC_ClearFlag_ALRA]] | Clear Alarm A flag |
| [[LL_RTC_ClearFlag_ALRB]] | Clear Alarm B flag |
| [[LL_RTC_ClearFlag_ITS]] | Clear Internal Time-stamp flag |
| [[LL_RTC_ClearFlag_RS]] | Clear Registers synchronization flag |
| [[LL_RTC_ClearFlag_SSRU]] | Clear SSR Underflow flag |
| [[LL_RTC_ClearFlag_TAMP1]] | Clear tamper 1 detection flag. |
| [[LL_RTC_ClearFlag_TAMP2]] | Clear tamper 2 detection flag. |
| [[LL_RTC_ClearFlag_TAMP3]] | Clear tamper 3 detection flag. |
| [[LL_RTC_ClearFlag_TS]] | Clear Time-stamp flag |
| [[LL_RTC_ClearFlag_TSOV]] | Clear Time-stamp overflow flag |
| [[LL_RTC_ClearFlag_WUT]] | Clear Wakeup timer flag |
| [[LL_RTC_DATE_Config]] | Set date (WeekDay, Day, Month and Year) in BCD format |
| [[LL_RTC_DATE_Get]] | Get date (WeekDay, Day, Month and Year) in BCD format |
| [[LL_RTC_DATE_GetDay]] | Get Day in BCD format |
| [[LL_RTC_DATE_GetMonth]] | Get Month in BCD format |
| [[LL_RTC_DATE_GetWeekDay]] | Get Week day |
| [[LL_RTC_DATE_GetYear]] | Get Year in BCD format |
| [[LL_RTC_DATE_Init]] | Set the RTC current date. |
| [[LL_RTC_DATE_SetDay]] | Set Day in BCD format |
| [[LL_RTC_DATE_SetMonth]] | Set Month in BCD format |
| [[LL_RTC_DATE_SetWeekDay]] | Set Week day |
| [[LL_RTC_DATE_SetYear]] | Set Year in BCD format |
| [[LL_RTC_DATE_StructInit]] | Set each @ref LL_RTC_DateTypeDef field to default value (date = Monday, January 01 xx00) |
| [[LL_RTC_DeInit]] | De-Initializes the RTC registers to their default reset values. |
| [[LL_RTC_DisableAlarmPullUp]] | Disable internal pull-up in output mode. |
| [[LL_RTC_DisableIT_ALRA]] | Disable Alarm A interrupt |
| [[LL_RTC_DisableIT_ALRB]] | Disable Alarm B interrupt |
| [[LL_RTC_DisableIT_SSRU]] | Disable SSR Underflow interrupt |
| [[LL_RTC_DisableIT_TAMP]] | Disable all Tamper Interrupt |
| [[LL_RTC_DisableIT_TAMP1]] | Disable tamper 1 interrupt. |
| [[LL_RTC_DisableIT_TAMP2]] | Disable tamper 2 interrupt. |
| [[LL_RTC_DisableIT_TAMP3]] | Disable tamper 3 interrupt. |
| [[LL_RTC_DisableIT_TS]] | Disable Time-stamp interrupt |
| [[LL_RTC_DisableIT_WUT]] | Disable Wakeup timer interrupt |
| [[LL_RTC_DisableInitMode]] | Disable initialization mode (Free running mode) |
| [[LL_RTC_DisableOutRemap]] | Disable RTC_OUT remap |
| [[LL_RTC_DisableOutput2]] | Disable RTC_OUT2 output |
| [[LL_RTC_DisableRefClock]] | Disable RTC_REFIN reference clock detection (50 or 60 Hz) |
| [[LL_RTC_DisableShadowRegBypass]] | Disable Bypass the shadow registers |
| [[LL_RTC_DisableTamperOutput]] | Disable tamper output. |
| [[LL_RTC_DisableWriteProtection]] | Disable the write protection for RTC registers. |
| [[LL_RTC_EnableAlarmPullUp]] | Enable internal pull-up in output mode. |
| [[LL_RTC_EnableIT_ALRA]] | Enable Alarm A interrupt |
| [[LL_RTC_EnableIT_ALRB]] | Enable Alarm B interrupt |
| [[LL_RTC_EnableIT_SSRU]] | Enable SSR Underflow interrupt |
| [[LL_RTC_EnableIT_TAMP]] | Enable all Tamper Interrupt |
| [[LL_RTC_EnableIT_TAMP1]] | Enable tamper 1 interrupt. |
| [[LL_RTC_EnableIT_TAMP2]] | Enable tamper 2 interrupt. |
| [[LL_RTC_EnableIT_TAMP3]] | Enable tamper 3 interrupt. |
| [[LL_RTC_EnableIT_TS]] | Enable Time-stamp interrupt |
| [[LL_RTC_EnableIT_WUT]] | Enable Wakeup timer interrupt |
| [[LL_RTC_EnableInitMode]] | Enable initialization mode |
| [[LL_RTC_EnableOutRemap]] | Enable RTC_OUT remap |
| [[LL_RTC_EnableOutput2]] | Enable RTC_OUT2 output |
| [[LL_RTC_EnableRefClock]] | Enable RTC_REFIN reference clock detection (50 or 60 Hz) |
| [[LL_RTC_EnableShadowRegBypass]] | Enable Bypass the shadow registers |
| [[LL_RTC_EnableTamperOutput]] | Enable tamper output. |
| [[LL_RTC_EnableWriteProtection]] | Enable the write protection for RTC registers. |
| [[LL_RTC_EnterInitMode]] | Enters the RTC Initialization mode. |
| [[LL_RTC_ExitInitMode]] | Exit the RTC Initialization mode. |
| [[LL_RTC_GetAlarmOutEvent]] | Get the flag to be routed to RTC_ALARM output |
| [[LL_RTC_GetAlarmOutputType]] | Get RTC_ALARM output type (ALARM in push-pull or open-drain output) |
| [[LL_RTC_GetAsynchPrescaler]] | Get Asynchronous prescaler factor |
| [[LL_RTC_GetBinMixBCDU]] | Get Binary Mix mode BCDU |
| [[LL_RTC_GetBinaryMode]] | Get Binary mode (Sub Second Register) |
| [[LL_RTC_GetHourFormat]] | Get Hours format (24 hour/day or AM/PM hour format) |
| [[LL_RTC_GetOutputPolarity]] | Get Output polarity |
| [[LL_RTC_GetSynchPrescaler]] | Get Synchronous prescaler factor |
| [[LL_RTC_Init]] | Initializes the RTC registers according to the specified parameters in RTC_InitStruct. |
| [[LL_RTC_IsActiveFlag_ALRA]] | Get Alarm A flag |
| [[LL_RTC_IsActiveFlag_ALRAM]] | Get Alarm A masked flag. |
| [[LL_RTC_IsActiveFlag_ALRAW]] | Get Alarm A write flag |
| [[LL_RTC_IsActiveFlag_ALRB]] | Get Alarm B flag |
| [[LL_RTC_IsActiveFlag_ALRBM]] | Get Alarm B masked flag. |
| [[LL_RTC_IsActiveFlag_ALRBW]] | Get Alarm B write flag |
| [[LL_RTC_IsActiveFlag_INIT]] | Get Initialization flag |
| [[LL_RTC_IsActiveFlag_INITS]] | Get Initialization status flag |
| [[LL_RTC_IsActiveFlag_ITS]] | Get Internal Time-stamp flag |
| [[LL_RTC_IsActiveFlag_ITSM]] | Get Internal Time-stamp masked flag. |
| [[LL_RTC_IsActiveFlag_RECALP]] | Get Recalibration pending Flag |
| [[LL_RTC_IsActiveFlag_RS]] | Get Registers synchronization flag |
| [[LL_RTC_IsActiveFlag_SHP]] | Get Shift operation pending flag |
| [[LL_RTC_IsActiveFlag_SSRU]] | Get SSR Underflow flag |
| [[LL_RTC_IsActiveFlag_SSRUM]] | Get SSR Underflow masked flag. |
| [[LL_RTC_IsActiveFlag_TAMP1]] | Get tamper 1 detection flag. |
| [[LL_RTC_IsActiveFlag_TAMP1M]] | Get tamper 1 interrupt masked flag. |
| [[LL_RTC_IsActiveFlag_TAMP2]] | Get tamper 2 detection flag. |
| [[LL_RTC_IsActiveFlag_TAMP2M]] | Get tamper 2 interrupt masked flag. |
| [[LL_RTC_IsActiveFlag_TAMP3]] | Get tamper 3 detection flag. |
| [[LL_RTC_IsActiveFlag_TAMP3M]] | Get tamper 3 interrupt masked flag. |
| [[LL_RTC_IsActiveFlag_TS]] | Get Time-stamp flag |
| [[LL_RTC_IsActiveFlag_TSM]] | Get Time-stamp masked flag. |
| [[LL_RTC_IsActiveFlag_TSOV]] | Get Time-stamp overflow flag |
| [[LL_RTC_IsActiveFlag_TSOVM]] | Get Time-stamp overflow masked flag. |
| [[LL_RTC_IsActiveFlag_WUT]] | Get Wakeup timer flag |
| [[LL_RTC_IsActiveFlag_WUTM]] | Get Wakeup timer masked flag. |
| [[LL_RTC_IsActiveFlag_WUTW]] | Get Wakeup timer write flag |
| [[LL_RTC_IsAlarmPullUpEnabled]] | Check if internal pull-up in output mode is enabled or not. |
| [[LL_RTC_IsEnabledIT_ALRA]] | Check if Alarm A interrupt is enabled or not |
| [[LL_RTC_IsEnabledIT_ALRB]] | Check if Alarm B interrupt is enabled or not |
| [[LL_RTC_IsEnabledIT_SSRU]] | Check if SSR Underflow interrupt is enabled or not |
| [[LL_RTC_IsEnabledIT_TAMP]] | Check if all the TAMPER interrupts are enabled or not |
| [[LL_RTC_IsEnabledIT_TAMP1]] | Check if tamper 1 interrupt is enabled or not. |
| [[LL_RTC_IsEnabledIT_TAMP2]] | Check if tamper 2 interrupt is enabled or not. |
| [[LL_RTC_IsEnabledIT_TAMP3]] | Check if tamper 3 interrupt is enabled or not. |
| [[LL_RTC_IsEnabledIT_TS]] | Check if Time-stamp interrupt is enabled or not |
| [[LL_RTC_IsEnabledIT_WUT]] | Check if Wakeup timer interrupt is enabled or not |
| [[LL_RTC_IsOutput2Enabled]] | Check if RTC_OUT2 output is enabled or not. |
| [[LL_RTC_IsShadowRegBypassEnabled]] | Check if Shadow registers bypass is enabled or not. |
| [[LL_RTC_IsTamperOutputEnabled]] | Check if tamper output is enabled or not. |
| [[LL_RTC_SetAlarmOutEvent]] | Select the flag to be routed to RTC_ALARM output |
| [[LL_RTC_SetAlarmOutputType]] | Set RTC_ALARM output type (ALARM in push-pull or open-drain output) |
| [[LL_RTC_SetAsynchPrescaler]] | Set Asynchronous prescaler factor |
| [[LL_RTC_SetBinMixBCDU]] | Set Binary Mix mode BCDU |
| [[LL_RTC_SetBinaryMode]] | Set Binary mode (Sub Second Register) |
| [[LL_RTC_SetHourFormat]] | Set Hours format (24 hour/day or AM/PM hour format) |
| [[LL_RTC_SetOutputPolarity]] | Set Output polarity (pin is low when ALRAF/ALRBF/WUTF is asserted) |
| [[LL_RTC_SetSynchPrescaler]] | Set Synchronous prescaler factor |
| [[LL_RTC_StructInit]] | Set each @ref LL_RTC_InitTypeDef field to default value. |
| [[LL_RTC_TAMPER_Disable]] | Clear TAMPx input detection |
| [[LL_RTC_TAMPER_DisableActiveLevel]] | Disable Active level for Tamper input |
| [[LL_RTC_TAMPER_DisableEraseBKP]] | Disable backup register erase after Tamper event detection |
| [[LL_RTC_TAMPER_DisableMask]] | Disable Tamper mask flag |
| [[LL_RTC_TAMPER_DisablePullUp]] | Disable RTC_TAMPx pull-up disable (Disable precharge of RTC_TAMPx pins) |
| [[LL_RTC_TAMPER_Enable]] | Enable TAMPx input detection |
| [[LL_RTC_TAMPER_EnableActiveLevel]] | Enable Active level for Tamper input |
| [[LL_RTC_TAMPER_EnableEraseBKP]] | Enable backup register erase after Tamper event detection |
| [[LL_RTC_TAMPER_EnableMask]] | Enable Tamper mask flag |
| [[LL_RTC_TAMPER_EnablePullUp]] | Enable RTC_TAMPx pull-up disable ( Precharge RTC_TAMPx pins before sampling) |
| [[LL_RTC_TAMPER_GetFilterCount]] | Get RTC_TAMPx filter count |
| [[LL_RTC_TAMPER_GetPrecharge]] | Get RTC_TAMPx precharge duration |
| [[LL_RTC_TAMPER_GetSamplingFreq]] | Get Tamper sampling frequency |
| [[LL_RTC_TAMPER_SetFilterCount]] | Set RTC_TAMPx filter count |
| [[LL_RTC_TAMPER_SetPrecharge]] | Set RTC_TAMPx precharge duration |
| [[LL_RTC_TAMPER_SetSamplingFreq]] | Set Tamper sampling frequency |
| [[LL_RTC_TIME_Config]] | Set time (hour, minute and second) in BCD format |
| [[LL_RTC_TIME_DecHour]] | Subtract 1 hour (winter time change) |
| [[LL_RTC_TIME_DisableDayLightStore]] | Disable memorization whether the daylight saving time change has been performed. |
| [[LL_RTC_TIME_EnableDayLightStore]] | Memorize whether the daylight saving time change has been performed |
| [[LL_RTC_TIME_Get]] | Get time (hour, minute and second) in BCD format |
| [[LL_RTC_TIME_GetFormat]] | Get time format (AM or PM notation) |
| [[LL_RTC_TIME_GetHour]] | Get Hours in BCD format |
| [[LL_RTC_TIME_GetMinute]] | Get Minutes in BCD format |
| [[LL_RTC_TIME_GetSecond]] | Get Seconds in BCD format |
| [[LL_RTC_TIME_GetSubSecond]] | Get Sub second value in the synchronous prescaler counter. |
| [[LL_RTC_TIME_IncHour]] | Add 1 hour (summer time change) |
| [[LL_RTC_TIME_Init]] | Set the RTC current time. |
| [[LL_RTC_TIME_IsDayLightStoreEnabled]] | Check if RTC Day Light Saving stored operation has been enabled or not |
| [[LL_RTC_TIME_SetFormat]] | Set time format (AM/24-hour or PM notation) |
| [[LL_RTC_TIME_SetHour]] | Set Hours in BCD format |
| [[LL_RTC_TIME_SetMinute]] | Set Minutes in BCD format |
| [[LL_RTC_TIME_SetSecond]] | Set Seconds in BCD format |
| [[LL_RTC_TIME_StructInit]] | Set each @ref LL_RTC_TimeTypeDef field to default value (Time = 00h:00min:00sec). |
| [[LL_RTC_TIME_Synchronize]] | Synchronize to a remote clock with a high degree of precision. |
| [[LL_RTC_TS_Disable]] | Disable Timestamp |
| [[LL_RTC_TS_DisableInternalEvent]] | Disable internal event timestamp |
| [[LL_RTC_TS_DisableOnTamper]] | Disable timestamp on tamper detection event |
| [[LL_RTC_TS_Enable]] | Enable Timestamp |
| [[LL_RTC_TS_EnableInternalEvent]] | Enable internal event timestamp |
| [[LL_RTC_TS_EnableOnTamper]] | Activate timestamp on tamper detection event |
| [[LL_RTC_TS_GetActiveEdge]] | Get Time-stamp event active edge |
| [[LL_RTC_TS_GetDate]] | Get Timestamp date (WeekDay, Day and Month) in BCD format |
| [[LL_RTC_TS_GetDay]] | Get Timestamp Day in BCD format |
| [[LL_RTC_TS_GetHour]] | Get Timestamp Hours in BCD format |
| [[LL_RTC_TS_GetMinute]] | Get Timestamp Minutes in BCD format |
| [[LL_RTC_TS_GetMonth]] | Get Timestamp Month in BCD format |
| [[LL_RTC_TS_GetSecond]] | Get Timestamp Seconds in BCD format |
| [[LL_RTC_TS_GetSubSecond]] | Get time-stamp sub second value |
| [[LL_RTC_TS_GetTime]] | Get Timestamp time (hour, minute and second) in BCD format |
| [[LL_RTC_TS_GetTimeFormat]] | Get Timestamp AM/PM notation (AM or 24-hour format) |
| [[LL_RTC_TS_GetWeekDay]] | Get Timestamp Week day |
| [[LL_RTC_TS_SetActiveEdge]] | Set Time-stamp event active edge |
| [[LL_RTC_WAKEUP_Disable]] | Disable Wakeup timer |
| [[LL_RTC_WAKEUP_Enable]] | Enable Wakeup timer |
| [[LL_RTC_WAKEUP_GetAutoClr]] | Get Wakeup auto-clear value |
| [[LL_RTC_WAKEUP_GetAutoReload]] | Get Wakeup auto-reload value |
| [[LL_RTC_WAKEUP_GetClock]] | Get Wakeup clock |
| [[LL_RTC_WAKEUP_IsEnabled]] | Check if Wakeup timer is enabled or not |
| [[LL_RTC_WAKEUP_SetAutoClr]] | Set Wakeup auto-clear value |
| [[LL_RTC_WAKEUP_SetAutoReload]] | Set Wakeup auto-reload value |
| [[LL_RTC_WAKEUP_SetClock]] | Select Wakeup clock |
| [[LL_RTC_WaitForSynchro]] | Waits until the RTC Time and Day registers (RTC_TR and RTC_DR) are synchronized with RTC APB clock. |

## Related
- [[Real-Time Clock]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
