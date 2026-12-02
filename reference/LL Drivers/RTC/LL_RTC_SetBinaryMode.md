---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 8104a8d6d0ce
---
# LL_RTC_SetBinaryMode

**Set Binary mode (Sub Second Register)**

```c
void LL_RTC_SetBinaryMode(RTC_TypeDef *RTCx, uint32_t BinaryMode);
```

## Parameters
- `RTCx`: RTC Instance
- `BinaryMode`: can be one of the following values: LL_RTC_BINARY_NONE LL_RTC_BINARY_ONLY LL_RTC_BINARY_BINARY_MIX

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function).

## Registers it touches
- `RTC_ICSR` `BIN`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
