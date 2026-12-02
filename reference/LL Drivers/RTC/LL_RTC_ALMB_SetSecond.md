---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 6f1377004a0c
---
# LL_RTC_ALMB_SetSecond

**Set ALARM B Seconds in BCD format**

```c
void LL_RTC_ALMB_SetSecond(RTC_TypeDef *RTCx, uint32_t Seconds);
```

## Parameters
- `RTCx`: RTC Instance
- `Seconds`: Value between Min_Data=0x00 and Max_Data=0x59

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Seconds from binary to BCD format

## Registers it touches
- `RTC_ALRMBR` `SU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
