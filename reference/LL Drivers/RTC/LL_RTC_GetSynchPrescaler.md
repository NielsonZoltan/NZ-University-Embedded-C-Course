---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d268077d10b7
---
# LL_RTC_GetSynchPrescaler

**Get Synchronous prescaler factor**

```c
uint32_t LL_RTC_GetSynchPrescaler(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data = 0 and Max_Data = 0x7FFF

## Registers it touches
- `RTC_PRER` `PREDIV_S`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
