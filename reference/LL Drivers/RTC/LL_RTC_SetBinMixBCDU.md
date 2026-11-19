---
tags: [reference, function, ll, module-rtc]
status: stub
gen: e0b6afadb6d8
---
# LL_RTC_SetBinMixBCDU

**Set Binary Mix mode BCDU**

```c
void LL_RTC_SetBinMixBCDU(RTC_TypeDef *RTCx, uint32_t BinMixBcdU);
```

## Parameters
- `RTCx`: RTC Instance
- `BinMixBcdU`: can be one of the following values: LL_RTC_BINARY_MIX_BCDU_0 LL_RTC_BINARY_MIX_BCDU_1 LL_RTC_BINARY_MIX_BCDU_2 LL_RTC_BINARY_MIX_BCDU_3 LL_RTC_BINARY_MIX_BCDU_4 LL_RTC_BINARY_MIX_BCDU_5 LL_RTC_BINARY_MIX_BCDU_6 LL_RTC_BINARY_MIX_BCDU_7

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function).

## Registers it touches
- `RTC_ICSR` `BCDU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
