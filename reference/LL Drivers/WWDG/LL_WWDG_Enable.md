---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 7b6df43c70a1
---
# LL_WWDG_Enable

**Enable Window Watchdog. The watchdog is always disabled after a reset.**

```c
void LL_WWDG_Enable(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
None

## Notes from ST
- It is enabled by setting the WDGA bit in the WWDG_CR register, then it cannot be disabled again except by a reset. This bit is set by software and only cleared by hardware after a reset. When WDGA = 1, the watchdog can generate a reset.

## Registers it touches
- [[WWDG_CR.WDGA]] (`CR` `WDGA`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
