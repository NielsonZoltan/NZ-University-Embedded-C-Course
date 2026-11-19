---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 184bff0fafbb
---
# LL_RTC_DisableWriteProtection

**Disable the write protection for RTC registers.**

```c
void LL_RTC_DisableWriteProtection(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_WPR` `KEY`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
