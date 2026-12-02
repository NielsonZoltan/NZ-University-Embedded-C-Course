---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 089aaaa3f197
---
# LL_RTC_EnableInitMode

**Enable initialization mode**

```c
void LL_RTC_EnableInitMode(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Initialization mode is used to program time and date register (RTC_TR and RTC_DR) and prescaler register (RTC_PRER). Counters are stopped and start counting from the new value when INIT is reset.

## Registers it touches
- `RTC_ICSR` `INIT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
