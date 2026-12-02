---
tags: [reference, function, hal, module-core]
status: stub
gen: f82a30a0b537
---
# HAL_SYSCFG_SRAM2Erase

**Start a hardware SRAM2 erase operation.**

```c
void HAL_SYSCFG_SRAM2Erase(void);
```

## Returns
None

## Notes from ST
- As long as SRAM2 is not erased the SRAM2ER bit will be set. This bit is automatically reset at the end of the SRAM2 erase operation.

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
