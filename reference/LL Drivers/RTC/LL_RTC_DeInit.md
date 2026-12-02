---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c78e69392857
---
# LL_RTC_DeInit

**De-Initializes the RTC registers to their default reset values.**

```c
ErrorStatus LL_RTC_DeInit(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC registers are de-initialized - ERROR: RTC registers are not de-initialized

## Notes from ST
- This function does not reset the RTC Clock source and RTC Backup Data registers.

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
