---
tags: [reference, function, ll, module-rtc]
status: stub
gen: dbb0f91e0eec
---
# LL_RTC_IsEnabledIT_TAMP3

**Check if tamper 3 interrupt is enabled or not.**

```c
uint32_t LL_RTC_IsEnabledIT_TAMP3(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `TAMP_IER` `TAMP3IE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
