---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 948b0224f1fe
---
# LL_WWDG_IsActiveFlag_EWKUP

**Indicates if the WWDG Early Wakeup Interrupt Flag is set or not.**

```c
uint32_t LL_WWDG_IsActiveFlag_EWKUP(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- This bit is set by hardware when the counter has reached the value 0x40. It must be cleared by software by writing 0. A write of 1 has no effect. This bit is also set if the interrupt is not enabled.

## Registers it touches
- [[WWDG_SR.EWIF]] (`SR` `EWIF`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
