---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 2a75f8a999ce
---
# LL_RTC_CAL_LowPower_Enable

**Enable Calibration Low Power**

```c
void LL_RTC_CAL_LowPower_Enable(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- Bit can be written only when RECALPF is set to 0

## Registers it touches
- `RTC_CALR` `LPCAL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
