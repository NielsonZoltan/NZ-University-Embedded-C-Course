---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: aa634ace6acc
---
# LL_IWDG_IsActiveFlag_WVU

**Check if flag Window Value Update is set or not**

```c
uint32_t LL_IWDG_IsActiveFlag_WVU(const IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[IWDG_SR.WVU]] (`SR` `WVU`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
