---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 9f8f8d1d8730
---
# HAL_PWR_DisableSleepOnExit

**Disable Sleep-On-Exit feature when returning from Handler mode to Thread mode.**

```c
void HAL_PWR_DisableSleepOnExit(void);
```

## Returns
None

## Notes from ST
- Clear SLEEPONEXIT bit of SCR register. When this bit is set, the processor re-enters SLEEP mode when an interruption handling is over.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
