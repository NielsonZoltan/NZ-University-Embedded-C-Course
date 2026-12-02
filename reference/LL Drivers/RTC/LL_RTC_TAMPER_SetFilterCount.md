---
tags: [reference, function, ll, module-rtc]
status: stub
gen: e025b7bbdb7e
---
# LL_RTC_TAMPER_SetFilterCount

**Set RTC_TAMPx filter count**

```c
void LL_RTC_TAMPER_SetFilterCount(TAMP_TypeDef *TAMPx, uint32_t FilterCount);
```

## Parameters
- `TAMPx`: TAMP Instance
- `FilterCount`: This parameter can be one of the following values: LL_RTC_TAMPER_FILTER_DISABLE LL_RTC_TAMPER_FILTER_2SAMPLE LL_RTC_TAMPER_FILTER_4SAMPLE LL_RTC_TAMPER_FILTER_8SAMPLE

## Returns
None

## Registers it touches
- `TAMP_FLTCR` `TAMPFLT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
