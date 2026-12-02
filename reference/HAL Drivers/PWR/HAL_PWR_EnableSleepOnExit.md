---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 098af23a70c3
---
# HAL_PWR_EnableSleepOnExit

**Indicate Sleep-On-Exit when returning from Handler mode to Thread mode.**

```c
void HAL_PWR_EnableSleepOnExit(void);
```

## Returns
None

## Notes from ST
- Set SLEEPONEXIT bit of SCR register. When this bit is set, the processor re-enters SLEEP mode when an interruption handling is over. Setting this bit is useful when the processor is expected to run only on interruptions handling.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
