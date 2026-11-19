---
tags: [reference, function, ll, module-rtc]
status: stub
gen: f5c7a66c1a6e
---
# LL_RTC_IsActiveFlag_TAMP1

**Get tamper 1 detection flag.**

```c
uint32_t LL_RTC_IsActiveFlag_TAMP1(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `TAMP_SR` `TAMP1F`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
