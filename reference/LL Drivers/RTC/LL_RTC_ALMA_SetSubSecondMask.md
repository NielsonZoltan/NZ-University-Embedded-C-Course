---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c43d6555c895
---
# LL_RTC_ALMA_SetSubSecondMask

**Set Alarm A Mask the most-significant bits starting at this bit**

```c
void LL_RTC_ALMA_SetSubSecondMask(RTC_TypeDef *RTCx, uint32_t Mask);
```

## Parameters
- `RTCx`: RTC Instance
- `Mask`: If binary mode is none, Value between Min_Data=0x0 and Max_Data=0xF else Value between Min_Data=0x0 and Max_Data=0x3F

## Returns
None

## Notes from ST
- This register can be written only when ALRAE is reset in RTC_CR register, or in initialization mode.

## Registers it touches
- `RTC_ALRMASSR` `MASKSS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
