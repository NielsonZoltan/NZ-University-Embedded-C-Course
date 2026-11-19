---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 5419b52714a5
---
# LL_LPTIM_GetRepetition

**Get the repetition value**

```c
uint32_t LL_LPTIM_GetRepetition(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
Repetition Value between Min_Data=0x00 and Max_Data=0xFF

## Registers it touches
- [[LPTIM1_RCR.REP]] (`RCR` `REP`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
