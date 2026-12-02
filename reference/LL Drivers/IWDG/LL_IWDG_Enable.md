---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: 49909047a887
---
# LL_IWDG_Enable

**Start the Independent Watchdog**

```c
void LL_IWDG_Enable(IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
None

## Notes from ST
- Except if the hardware watchdog option is selected

## Registers it touches
- [[IWDG_KR.KEY]] (`KR` `KEY`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
