---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 2913b5852696
---
# LL_LPTIM_SetRepetition

**Set the repetition value**

```c
void LL_LPTIM_SetRepetition(LPTIM_TypeDef *LPTIMx, uint32_t Repetition);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Repetition`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Notes from ST
- The LPTIMx_RCR register content must only be modified when the LPTIM is enabled

## Registers it touches
- [[LPTIM1_RCR.REP]] (`RCR` `REP`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
