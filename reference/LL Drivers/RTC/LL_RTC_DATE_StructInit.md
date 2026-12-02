---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 24f1be5cec07
---
# LL_RTC_DATE_StructInit

**Set each @ref LL_RTC_DateTypeDef field to default value (date = Monday, January 01 xx00)**

```c
void LL_RTC_DATE_StructInit(LL_RTC_DateTypeDef *RTC_DateStruct);
```

## Parameters
- `RTC_DateStruct`: pointer to a @ref LL_RTC_DateTypeDef structure which will be initialized.

## Returns
None

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
