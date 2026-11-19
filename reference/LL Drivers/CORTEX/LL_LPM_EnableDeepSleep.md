---
tags: [reference, function, ll, module-cortex]
status: stub
gen: a26f546c7eae
---
# LL_LPM_EnableDeepSleep

**Processor uses deep sleep as its low power mode**

```c
void LL_LPM_EnableDeepSleep(void);
```

## Returns
None

## Registers it touches
- `SCB_SCR` `SLEEPDEEP`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
