---
tags: [reference, function, ll, module-rtc]
status: stub
gen: fbece380bedb
---
# LL_RTC_CAL_SetPulse

**Insert or not One RTCCLK pulse every 2exp11 pulses (frequency increased by 488.5 ppm)**

```c
void LL_RTC_CAL_SetPulse(RTC_TypeDef *RTCx, uint32_t Pulse);
```

## Parameters
- `RTCx`: RTC Instance
- `Pulse`: This parameter can be one of the following values: LL_RTC_CALIB_INSERTPULSE_NONE LL_RTC_CALIB_INSERTPULSE_SET

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- Bit can be written only when RECALPF is set to 0

## Registers it touches
- `RTC_CALR` `CALP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
