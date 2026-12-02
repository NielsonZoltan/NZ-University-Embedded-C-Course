---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d65112249659
---
# LL_RTC_ALMB_DisableWeekday

**Disable AlarmB Week day selection (DU[3:0] represents the date )**

```c
void LL_RTC_ALMB_DisableWeekday(RTC_TypeDef *RTCx);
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
