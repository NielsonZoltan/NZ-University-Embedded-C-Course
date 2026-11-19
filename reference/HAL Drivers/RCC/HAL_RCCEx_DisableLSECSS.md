---
tags: [reference, function, hal, module-rcc]
status: stub
gen: a751e91f3e63
---
# HAL_RCCEx_DisableLSECSS

**Disable the LSE Clock Security System.**

```c
void HAL_RCCEx_DisableLSECSS(void);
```

## Returns
None

## Notes from ST
- LSE Clock Security System can only be disabled after a LSE failure detection.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
