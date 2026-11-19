---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 07788e80b41c
---
# HAL_RCCEx_EnableLSECSS_IT

**Enable the LSE Clock Security System Interrupt & corresponding EXTI line.**

```c
void HAL_RCCEx_EnableLSECSS_IT(void);
```

## Returns
None

## Notes from ST
- LSE Clock Security System Interrupt is mapped on RTC EXTI line 19

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
