---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: bc439258565c
---
# LL_WWDG_GetPrescaler

**Return current Watchdog Prescaler Value**

```c
uint32_t LL_WWDG_GetPrescaler(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[WWDG_CFR.WDGTB]] (`CFR` `WDGTB`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
