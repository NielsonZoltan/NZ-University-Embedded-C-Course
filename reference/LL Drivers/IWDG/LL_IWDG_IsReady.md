---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: c5dbdfe3ea88
---
# LL_IWDG_IsReady

**Check if all flags Prescaler, Reload & Window Value Update are reset or not**

```c
uint32_t LL_IWDG_IsReady(const IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
State of bits (1 or 0).

## Registers it touches
- [[IWDG_SR.WVU]] (`SR` `WVU`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
