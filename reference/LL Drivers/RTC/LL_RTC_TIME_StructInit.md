---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 8a8cc8613b00
---
# LL_RTC_TIME_StructInit

**Set each @ref LL_RTC_TimeTypeDef field to default value (Time = 00h:00min:00sec).**

```c
void LL_RTC_TIME_StructInit(LL_RTC_TimeTypeDef *RTC_TimeStruct);
```

## Parameters
- `RTC_TimeStruct`: pointer to a @ref LL_RTC_TimeTypeDef structure which will be initialized.

## Returns
None

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
