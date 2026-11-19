---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 3cf9c348fbd4
---
# HAL_PWR_EnableSEVOnPend

**Enable CORTEX M4 SEVONPEND bit.**

```c
void HAL_PWR_EnableSEVOnPend(void);
```

## Returns
None

## Notes from ST
- Set SEVONPEND bit of SCR register. When this bit is set, this causes WFE to wake up when an interrupt moves from inactive to pended.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
