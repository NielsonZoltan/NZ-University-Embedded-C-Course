---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 61d21d5ff3e7
---
# LL_RTC_WAKEUP_SetClock

**Select Wakeup clock**

```c
void LL_RTC_WAKEUP_SetClock(RTC_TypeDef *RTCx, uint32_t WakeupClock);
```

## Parameters
- `RTCx`: RTC Instance
- `WakeupClock`: This parameter can be one of the following values: LL_RTC_WAKEUPCLOCK_DIV_16 LL_RTC_WAKEUPCLOCK_DIV_8 LL_RTC_WAKEUPCLOCK_DIV_4 LL_RTC_WAKEUPCLOCK_DIV_2 LL_RTC_WAKEUPCLOCK_CKSPRE LL_RTC_WAKEUPCLOCK_CKSPRE_WUT

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- Bit can be written only when RTC_CR WUTE bit = 0 and RTC_ISR WUTWF bit = 1

## Registers it touches
- `RTC_CR` `WUCKSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
