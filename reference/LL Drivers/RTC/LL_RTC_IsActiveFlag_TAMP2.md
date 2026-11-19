---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5e4824c9e5fb
---
# LL_RTC_IsActiveFlag_TAMP2

**Get tamper 2 detection flag.**

```c
uint32_t LL_RTC_IsActiveFlag_TAMP2(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `TAMP_SR` `TAMP2F`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
