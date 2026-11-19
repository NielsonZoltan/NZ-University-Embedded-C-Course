---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d9825bdd46d5
---
# LL_RTC_TAMPER_SetPrecharge

**Set RTC_TAMPx precharge duration**

```c
void LL_RTC_TAMPER_SetPrecharge(TAMP_TypeDef *TAMPx, uint32_t Duration);
```

## Parameters
- `TAMPx`: TAMP Instance
- `Duration`: This parameter can be one of the following values: LL_RTC_TAMPER_DURATION_1RTCCLK LL_RTC_TAMPER_DURATION_2RTCCLK LL_RTC_TAMPER_DURATION_4RTCCLK LL_RTC_TAMPER_DURATION_8RTCCLK

## Returns
None

## Registers it touches
- `TAMP_FLTCR` `TAMPPRCH`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
