---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 48228cefb987
---
# LL_RTC_SetAsynchPrescaler

**Set Asynchronous prescaler factor**

```c
void LL_RTC_SetAsynchPrescaler(RTC_TypeDef *RTCx, uint32_t AsynchPrescaler);
```

## Parameters
- `RTCx`: RTC Instance
- `AsynchPrescaler`: Value between Min_Data = 0 and Max_Data = 0x7F

## Returns
None

## Registers it touches
- `RTC_PRER` `PREDIV_A`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
