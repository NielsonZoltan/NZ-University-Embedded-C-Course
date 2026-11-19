---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 352101399cd7
---
# LL_LPM_EnableEventOnPend

**Enabled events and all interrupts, including disabled interrupts, can wakeup the processor.**

```c
void LL_LPM_EnableEventOnPend(void);
```

## Returns
None

## Registers it touches
- `SCB_SCR` `SEVEONPEND`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
