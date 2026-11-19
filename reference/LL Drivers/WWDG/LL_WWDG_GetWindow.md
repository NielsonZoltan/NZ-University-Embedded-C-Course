---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 56d98f8635fc
---
# LL_WWDG_GetWindow

**Return current Watchdog Window Value (7 bits value)**

```c
uint32_t LL_WWDG_GetWindow(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
7 bit Watchdog Window value

## Registers it touches
- [[WWDG_CFR.W]] (`CFR` `W`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
