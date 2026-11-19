---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 7249bff5ecf8
---
# LL_WWDG_ClearFlag_EWKUP

**Clear WWDG Early Wakeup Interrupt Flag (EWIF)**

```c
void LL_WWDG_ClearFlag_EWKUP(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
None

## Registers it touches
- [[WWDG_SR.EWIF]] (`SR` `EWIF`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
