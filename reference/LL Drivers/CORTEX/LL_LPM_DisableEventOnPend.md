---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 029ba78f8d1e
---
# LL_LPM_DisableEventOnPend

**Only enabled interrupts or events can wakeup the processor, disabled interrupts are excluded**

```c
void LL_LPM_DisableEventOnPend(void);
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
