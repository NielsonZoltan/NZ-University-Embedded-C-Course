---
tags: [reference, function, ll, module-cortex]
status: stub
gen: ef38f81deb59
---
# LL_LPM_DisableSleepOnExit

**Do not sleep when returning to Thread mode.**

```c
void LL_LPM_DisableSleepOnExit(void);
```

## Returns
None

## Registers it touches
- `SCB_SCR` `SLEEPONEXIT`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
