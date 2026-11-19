---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 64fdf05474f4
---
# LL_HANDLER_EnableFault

**Enable a fault in System handler control register (SHCSR)**

```c
void LL_HANDLER_EnableFault(uint32_t Fault);
```

## Parameters
- `Fault`: This parameter can be a combination of the following values: LL_HANDLER_FAULT_USG LL_HANDLER_FAULT_BUS LL_HANDLER_FAULT_MEM

## Returns
None

## Registers it touches
- `SCB_SHCSR` `MEMFAULTENA`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
