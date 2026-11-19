---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 6c592aebcf16
---
# LL_WWDG_IsEnabled

**Checks if Window Watchdog is enabled**

```c
uint32_t LL_WWDG_IsEnabled(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[WWDG_CR.WDGA]] (`CR` `WDGA`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
