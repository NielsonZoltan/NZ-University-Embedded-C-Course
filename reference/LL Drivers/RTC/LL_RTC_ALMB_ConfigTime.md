---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 2caa746153dc
---
# LL_RTC_ALMB_ConfigTime

**Set Alarm B Time (hour, minute and second) in BCD format**

```c
void LL_RTC_ALMB_ConfigTime(RTC_TypeDef *RTCx, uint32_t Format12_24, uint32_t Hours, uint32_t Minutes, uint32_t Seconds);
```

## Parameters
- `RTCx`: RTC Instance
- `Format12_24`: This parameter can be one of the following values: LL_RTC_ALMB_TIME_FORMAT_AM LL_RTC_ALMB_TIME_FORMAT_PM
- `Hours`: Value between Min_Data=0x01 and Max_Data=0x12 or between Min_Data=0x00 and Max_Data=0x23
- `Minutes`: Value between Min_Data=0x00 and Max_Data=0x59
- `Seconds`: Value between Min_Data=0x00 and Max_Data=0x59

## Returns
None

## Registers it touches
- `RTC_ALRMBR` `SU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
