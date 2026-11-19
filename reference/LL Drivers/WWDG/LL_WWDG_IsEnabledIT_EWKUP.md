---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 55bbc5fefbeb
---
# LL_WWDG_IsEnabledIT_EWKUP

**Check if Early Wakeup Interrupt is enabled**

```c
uint32_t LL_WWDG_IsEnabledIT_EWKUP(WWDG_TypeDef *WWDGx);
```

## Parameters
- `WWDGx`: WWDG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[WWDG_CFR.EWI]] (`CFR` `EWI`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
