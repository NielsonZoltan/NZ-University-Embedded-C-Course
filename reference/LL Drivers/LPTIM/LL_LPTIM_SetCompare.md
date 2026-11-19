---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 8f070194db04
---
# LL_LPTIM_SetCompare

**Set the compare value**

```c
void LL_LPTIM_SetCompare(LPTIM_TypeDef *LPTIMx, uint32_t CompareValue);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `CompareValue`: Value between Min_Data=0x00 and Max_Data=0xFFFF

## Returns
None

## Notes from ST
- After a write to the LPTIMx_CMP register a new write operation to the same register can only be performed when the previous write operation is completed. Any successive write before the CMPOK flag is set, will lead to unpredictable results.

## Registers it touches
- [[LPTIM1_CMP.CMP]] (`CMP` `CMP`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
