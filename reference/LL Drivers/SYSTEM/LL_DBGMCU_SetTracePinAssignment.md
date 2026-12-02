---
tags: [reference, function, ll, module-system]
status: stub
gen: 8daf8ec81096
---
# LL_DBGMCU_SetTracePinAssignment

**Set Trace pin assignment control**

```c
void LL_DBGMCU_SetTracePinAssignment(uint32_t PinAssignment);
```

## Parameters
- `PinAssignment`: This parameter can be one of the following values: LL_DBGMCU_TRACE_NONE LL_DBGMCU_TRACE_ASYNCH LL_DBGMCU_TRACE_SYNCH_SIZE1 LL_DBGMCU_TRACE_SYNCH_SIZE2 LL_DBGMCU_TRACE_SYNCH_SIZE4

## Returns
None

## Registers it touches
- `DBGMCU_CR` `TRACE_MODE`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
