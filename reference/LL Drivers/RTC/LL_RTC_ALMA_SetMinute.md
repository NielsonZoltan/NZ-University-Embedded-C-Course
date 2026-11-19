---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5a1cf19cea81
---
# LL_RTC_ALMA_SetMinute

**Set ALARM A Minutes in BCD format**

```c
void LL_RTC_ALMA_SetMinute(RTC_TypeDef *RTCx, uint32_t Minutes);
```

## Parameters
- `RTCx`: RTC Instance
- `Minutes`: Value between Min_Data=0x00 and Max_Data=0x59

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Minutes from binary to BCD format

## Registers it touches
- `RTC_ALRMAR` `MNU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
