---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 98b1369d72f4
---
# LL_RTC_GetAsynchPrescaler

**Get Asynchronous prescaler factor**

```c
uint32_t LL_RTC_GetAsynchPrescaler(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data = 0 and Max_Data = 0x7F

## Registers it touches
- `RTC_PRER` `PREDIV_A`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
