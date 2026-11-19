---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 3f9d671894f8
---
# LL_RTC_ClearFlag_TAMP3

**Clear tamper 3 detection flag.**

```c
void LL_RTC_ClearFlag_TAMP3(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_SCR` `CTAMP3F`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
