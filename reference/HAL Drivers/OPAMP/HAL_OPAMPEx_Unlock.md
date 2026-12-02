---
tags: [reference, function, hal, module-opamp]
status: stub
gen: b8ceb09e4433
---
# HAL_OPAMPEx_Unlock

**Unlock the selected OPAMP configuration.**

```c
HAL_StatusTypeDef HAL_OPAMPEx_Unlock(OPAMP_HandleTypeDef* hopamp);
```

## Parameters
- `hopamp`: OPAMP handle

## Returns
HAL status

## Notes from ST
- This function must be called only when OPAMP is in state "locked".

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp_ex.c`
