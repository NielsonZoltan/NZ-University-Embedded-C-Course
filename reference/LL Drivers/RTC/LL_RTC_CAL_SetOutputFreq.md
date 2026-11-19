---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 8f0a21310c39
---
# LL_RTC_CAL_SetOutputFreq

**Set Calibration output frequency (1 Hz or 512 Hz)**

```c
void LL_RTC_CAL_SetOutputFreq(RTC_TypeDef *RTCx, uint32_t Frequency);
```

## Parameters
- `RTCx`: RTC Instance
- `Frequency`: This parameter can be one of the following values: LL_RTC_CALIB_OUTPUT_NONE LL_RTC_CALIB_OUTPUT_1HZ LL_RTC_CALIB_OUTPUT_512HZ

## Returns
None

## Notes from ST
- Bits are write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `COSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
