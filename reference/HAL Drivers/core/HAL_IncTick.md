---
tags: [reference, function, hal, module-core]
status: stub
gen: 732a34ee9b36
---
# HAL_IncTick

**This function is called to increment a global variable "uwTick" used as application time base.**

```c
void HAL_IncTick(void);
```

## Returns
None

## Notes from ST
- In the default implementation, this variable is incremented each 1ms in SysTick ISR.
- This function is declared as __weak to be overwritten in case of other implementations in user file.

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
