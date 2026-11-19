---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5fbc7d5dd393
---
# LL_RTC_ALMB_SetSubSecond

**Set Alarm B Sub seconds value**

```c
void LL_RTC_ALMB_SetSubSecond(RTC_TypeDef *RTCx, uint32_t Subsecond);
```

## Parameters
- `RTCx`: RTC Instance
- `Subsecond`: If binary mode is none, Value between Min_Data=0x0 and Max_Data=0x7FFF else Value between Min_Data=0x0 and Max_Data=0xFFFFFFFF

## Returns
None

## Registers it touches
- `RTC_ALRMBBINR` `SS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
