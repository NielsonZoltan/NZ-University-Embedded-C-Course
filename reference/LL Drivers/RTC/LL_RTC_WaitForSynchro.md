---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 1be53c596f21
---
# LL_RTC_WaitForSynchro

**Waits until the RTC Time and Day registers (RTC_TR and RTC_DR) are synchronized with RTC APB clock.**

```c
ErrorStatus LL_RTC_WaitForSynchro(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC registers are synchronised - ERROR: RTC registers are not synchronised

## Notes from ST
- The RTC Resynchronization mode is write protected, use the
- To read the calendar through the shadow registers after Calendar initialization, calendar update or after wakeup from low power modes the software must first clear the RSF flag. The software must then wait until it is set again before reading the calendar, which means that the calendar registers have been correctly copied into the RTC_TR and RTC_DR shadow registers.

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
