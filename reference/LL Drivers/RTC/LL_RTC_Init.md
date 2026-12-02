---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 158db36a7ed3
---
# LL_RTC_Init

**Initializes the RTC registers according to the specified parameters in RTC_InitStruct.**

```c
ErrorStatus LL_RTC_Init(RTC_TypeDef *RTCx, LL_RTC_InitTypeDef *RTC_InitStruct);
```

## Parameters
- `RTCx`: RTC Instance
- `RTC_InitStruct`: pointer to a @ref LL_RTC_InitTypeDef structure that contains the configuration information for the RTC peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC registers are initialized - ERROR: RTC registers are not initialized

## Notes from ST
- The RTC Prescaler register is write protected and can be written in initialization mode only.

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
