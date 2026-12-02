---
tags: [reference, function, ll, module-rtc]
status: stub
gen: e49774356821
---
# LL_RTC_DisableOutRemap

**Disable RTC_OUT remap**

```c
void LL_RTC_DisableOutRemap(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `OR` `OUT_RMP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
