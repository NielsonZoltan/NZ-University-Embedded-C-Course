---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b26009fe8a12
---
# LL_RTC_ClearFlag_TAMP2

**Clear tamper 2 detection flag.**

```c
void LL_RTC_ClearFlag_TAMP2(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_SCR` `CTAMP2F`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
