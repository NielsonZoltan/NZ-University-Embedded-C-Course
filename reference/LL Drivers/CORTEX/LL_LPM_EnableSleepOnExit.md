---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 0155356017ba
---
# LL_LPM_EnableSleepOnExit

**Configures sleep-on-exit when returning from Handler mode to Thread mode.**

```c
void LL_LPM_EnableSleepOnExit(void);
```

## Returns
None

## Notes from ST
- Setting this bit to 1 enables an interrupt-driven application to avoid returning to an empty main application.

## Registers it touches
- `SCB_SCR` `SLEEPONEXIT`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
