---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 8992328edeb6
---
# LL_RTC_ALMA_SetDay

**Set ALARM A Day in BCD format**

```c
void LL_RTC_ALMA_SetDay(RTC_TypeDef *RTCx, uint32_t Day);
```

## Parameters
- `RTCx`: RTC Instance
- `Day`: Value between Min_Data=0x01 and Max_Data=0x31

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Day from binary to BCD format

## Registers it touches
- `RTC_ALRMAR` `DU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
