---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 0d7ce3312af4
---
# LL_WWDG_EnableIT_EWKUP

**Enable the Early Wakeup Interrupt.**

```c
void LL_WWDG_EnableIT_EWKUP(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
None

## Notes from ST
- When set, an interrupt occurs whenever the counter reaches value 0x40. This interrupt is only cleared by hardware after a reset

## Registers it touches
- [[WWDG_CFR.EWI]] (`CFR` `EWI`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
