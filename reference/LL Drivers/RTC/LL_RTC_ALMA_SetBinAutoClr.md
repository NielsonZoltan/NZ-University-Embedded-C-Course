---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 36ca9934e270
---
# LL_RTC_ALMA_SetBinAutoClr

**Set Alarm A Binary mode auto clear**

```c
void LL_RTC_ALMA_SetBinAutoClr(RTC_TypeDef *RTCx, uint32_t BinaryAutoClr);
```

## Parameters
- `RTCx`: RTC Instance
- `BinaryAutoClr`: This parameter can be one of the following values: LL_RTC_ALMA_SUBSECONDBIN_AUTOCLR_NO LL_RTC_ALMA_SUBSECONDBIN_AUTOCLR_YES

## Returns
None

## Notes from ST
- This register can be written only when ALRAE is reset in RTC_CR register, or in initialization mode.

## Registers it touches
- `RTC_ALRABINR` `SSCLR`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
