---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 419fefd9f0d1
---
# LL_WWDG_GetCounter

**Return current Watchdog Counter Value (7 bits counter value)**

```c
uint32_t LL_WWDG_GetCounter(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
7 bit Watchdog Counter value

## Registers it touches
- [[WWDG_CR.T]] (`CR` `T`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
