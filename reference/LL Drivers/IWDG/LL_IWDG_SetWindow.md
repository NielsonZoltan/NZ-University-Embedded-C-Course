---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: fa4037421544
---
# LL_IWDG_SetWindow

**Specify high limit of the window value to be compared to the down-counter.**

```c
void LL_IWDG_SetWindow(IWDG_TypeDef *IWDGx, uint32_t Window);
```

## Parameters
- `IWDGx`: IWDG Instance
- `Window`: Value between Min_Data=0 and Max_Data=0x0FFF

## Returns
None

## Registers it touches
- [[IWDG_WINR.WIN]] (`WINR` `WIN`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
