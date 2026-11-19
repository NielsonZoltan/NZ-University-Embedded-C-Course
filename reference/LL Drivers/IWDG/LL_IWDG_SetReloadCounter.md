---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: be477c32d5c3
---
# LL_IWDG_SetReloadCounter

**Specify the IWDG down-counter reload value**

```c
void LL_IWDG_SetReloadCounter(IWDG_TypeDef *IWDGx, uint32_t Counter);
```

## Parameters
- `IWDGx`: IWDG Instance
- `Counter`: Value between Min_Data=0 and Max_Data=0x0FFF

## Returns
None

## Registers it touches
- [[IWDG_RLR.RL]] (`RLR` `RL`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
