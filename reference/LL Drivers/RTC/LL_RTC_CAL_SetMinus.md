---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 08f15398c3d0
---
# LL_RTC_CAL_SetMinus

**Set Calibration minus**

```c
void LL_RTC_CAL_SetMinus(RTC_TypeDef *RTCx, uint32_t CalibMinus);
```

## Parameters
- `RTCx`: RTC Instance
- `CalibMinus`: Value between Min_Data=0x00 and Max_Data=0x1FF

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- Bit can be written only when RECALPF is set to 0

## Registers it touches
- `RTC_CALR` `CALM`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
