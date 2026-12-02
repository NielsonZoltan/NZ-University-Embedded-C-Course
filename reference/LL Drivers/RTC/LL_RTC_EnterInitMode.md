---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ac054dc96a27
---
# LL_RTC_EnterInitMode

**Enters the RTC Initialization mode.**

```c
ErrorStatus LL_RTC_EnterInitMode(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC is in Init mode - ERROR: RTC is not in Init mode

## Notes from ST
- The RTC Initialization mode is write protected, use the

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
