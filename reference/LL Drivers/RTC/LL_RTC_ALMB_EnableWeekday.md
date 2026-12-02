---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 84ed99c0ab02
---
# LL_RTC_ALMB_EnableWeekday

**Enable AlarmB Week day selection (DU[3:0] represents the week day. DT[1:0] is do not care)**

```c
void LL_RTC_ALMB_EnableWeekday(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_ALRMBR` `WDSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
