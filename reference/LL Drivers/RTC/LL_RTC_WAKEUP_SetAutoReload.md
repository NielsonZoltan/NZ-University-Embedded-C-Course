---
tags: [reference, function, ll, module-rtc]
status: stub
gen: bb829b3c342e
---
# LL_RTC_WAKEUP_SetAutoReload

**Set Wakeup auto-reload value**

```c
void LL_RTC_WAKEUP_SetAutoReload(RTC_TypeDef *RTCx, uint32_t Value);
```

## Parameters
- `RTCx`: RTC Instance
- `Value`: Value between Min_Data=0x00 and Max_Data=0xFFFF

## Returns
None

## Notes from ST
- Bit can be written only when WUTWF is set to 1 in RTC_ISR

## Registers it touches
- `RTC_WUTR` `WUT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
