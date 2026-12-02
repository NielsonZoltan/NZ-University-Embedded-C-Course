---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 37c24bf1494c
---
# LL_RTC_CAL_SetPeriod

**Set the calibration cycle period**

```c
void LL_RTC_CAL_SetPeriod(RTC_TypeDef *RTCx, uint32_t Period);
```

## Parameters
- `RTCx`: RTC Instance
- `Period`: This parameter can be one of the following values: LL_RTC_CALIB_PERIOD_32SEC LL_RTC_CALIB_PERIOD_16SEC LL_RTC_CALIB_PERIOD_8SEC

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- Bit can be written only when RECALPF is set to 0

## Registers it touches
- `RTC_CALR` `CALW16`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
