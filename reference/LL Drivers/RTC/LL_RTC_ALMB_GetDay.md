---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c71d70cd7827
---
# LL_RTC_ALMB_GetDay

**Get ALARM B Day in BCD format**

```c
uint32_t LL_RTC_ALMB_GetDay(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x01 and Max_Data=0x31

## Notes from ST
- helper macro __LL_RTC_CONVERT_BCD2BIN is available to convert Day from BCD to Binary format

## Registers it touches
- `RTC_ALRMBR` `DU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
