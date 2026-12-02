---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 135e7c7fad60
---
# LL_RTC_TS_SetActiveEdge

**Set Time-stamp event active edge**

```c
void LL_RTC_TS_SetActiveEdge(RTC_TypeDef *RTCx, uint32_t Edge);
```

## Parameters
- `RTCx`: RTC Instance
- `Edge`: This parameter can be one of the following values: LL_RTC_TIMESTAMP_EDGE_RISING LL_RTC_TIMESTAMP_EDGE_FALLING

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- TSE must be reset when TSEDGE is changed to avoid unwanted TSF setting

## Registers it touches
- `RTC_CR` `ITSEDGE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
