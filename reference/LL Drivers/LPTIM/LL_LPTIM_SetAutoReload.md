---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 12202f90cc5b
---
# LL_LPTIM_SetAutoReload

**Set the auto reload value**

```c
void LL_LPTIM_SetAutoReload(LPTIM_TypeDef *LPTIMx, uint32_t AutoReload);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `AutoReload`: Value between Min_Data=0x0001 and Max_Data=0xFFFF

## Returns
None

## Notes from ST
- The LPTIMx_ARR register content must only be modified when the LPTIM is enabled
- After a write to the LPTIMx_ARR register a new write operation to the same register can only be performed when the previous write operation is completed. Any successive write before the ARROK flag is set, will lead to unpredictable results.
- autoreload value be strictly greater than the compare value.

## Registers it touches
- [[LPTIM1_ARR.ARR]] (`ARR` `ARR`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
