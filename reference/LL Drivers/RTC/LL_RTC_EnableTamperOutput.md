---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b3431a80d0de
---
# LL_RTC_EnableTamperOutput

**Enable tamper output.**

```c
void LL_RTC_EnableTamperOutput(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- When the tamper output is enabled, all external and internal tamper flags are ORed and routed to the TAMPALRM output.

## Registers it touches
- `RTC_CR` `TAMPOE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
