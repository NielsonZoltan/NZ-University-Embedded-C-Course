---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ea3224ebdead
---
# LL_RTC_SetSynchPrescaler

**Set Synchronous prescaler factor**

```c
void LL_RTC_SetSynchPrescaler(RTC_TypeDef *RTCx, uint32_t SynchPrescaler);
```

## Parameters
- `RTCx`: RTC Instance
- `SynchPrescaler`: Value between Min_Data = 0 and Max_Data = 0x7FFF

## Returns
None

## Registers it touches
- `RTC_PRER` `PREDIV_S`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
