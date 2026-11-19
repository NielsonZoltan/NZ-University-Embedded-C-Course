---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5ca45b4e90cd
---
# LL_RTC_TIME_SetMinute

**Set Minutes in BCD format**

```c
void LL_RTC_TIME_SetMinute(RTC_TypeDef *RTCx, uint32_t Minutes);
```

## Parameters
- `RTCx`: RTC Instance
- `Minutes`: Value between Min_Data=0x00 and Max_Data=0x59

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function)
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Minutes from binary to BCD format

## Registers it touches
- `RTC_TR` `MNU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
