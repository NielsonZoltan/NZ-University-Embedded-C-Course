---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ff8a4671f5d7
---
# LL_RTC_IsEnabledIT_TAMP2

**Check if tamper 2 interrupt is enabled or not.**

```c
uint32_t LL_RTC_IsEnabledIT_TAMP2(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `TAMP_IER` `TAMP2IE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
