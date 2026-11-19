---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: 0fd2f8a65c94
---
# LL_WWDG_SetPrescaler

**Set the time base of the prescaler (WDGTB).**

```c
void LL_WWDG_SetPrescaler(WWDG_TypeDef *WWDGx, uint32_t Prescaler);
```

## Parameters
- `WWDGx`: WWDG Instance
- `Prescaler`: This parameter can be one of the following values: LL_WWDG_PRESCALER_1 LL_WWDG_PRESCALER_2 LL_WWDG_PRESCALER_4 LL_WWDG_PRESCALER_8

## Returns
None

## Notes from ST
- Prescaler is used to apply ratio on PCLK clock, so that Watchdog counter is decremented every (4096 x 2expWDGTB) PCLK cycles

## Registers it touches
- [[WWDG_CFR.WDGTB]] (`CFR` `WDGTB`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
