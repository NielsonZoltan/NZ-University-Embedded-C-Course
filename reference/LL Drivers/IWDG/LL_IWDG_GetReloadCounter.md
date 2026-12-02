---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: 36ace45fc050
---
# LL_IWDG_GetReloadCounter

**Get the specified IWDG down-counter reload value**

```c
uint32_t LL_IWDG_GetReloadCounter(const IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
Value between Min_Data=0 and Max_Data=0x0FFF

## Registers it touches
- [[IWDG_RLR.RL]] (`RLR` `RL`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
