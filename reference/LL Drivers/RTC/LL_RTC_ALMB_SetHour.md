---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b42839b4b474
---
# LL_RTC_ALMB_SetHour

**Set ALARM B Hours in BCD format**

```c
void LL_RTC_ALMB_SetHour(RTC_TypeDef *RTCx, uint32_t Hours);
```

## Parameters
- `RTCx`: RTC Instance
- `Hours`: Value between Min_Data=0x01 and Max_Data=0x12 or between Min_Data=0x00 and Max_Data=0x23

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Hours from binary to BCD format

## Registers it touches
- `RTC_ALRMBR` `HU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
