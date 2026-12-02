---
tags: [reference, function, ll, module-rtc]
status: stub
gen: e9ea42999ac4
---
# LL_RTC_IsActiveFlag_SHP

**Get Shift operation pending flag**

```c
uint32_t LL_RTC_IsActiveFlag_SHP(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_ICSR` `SHPF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
