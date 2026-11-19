---
tags: [reference, function, hal, module-rcc]
status: stub
gen: e80c59d6918a
---
# HAL_RCC_NMI_IRQHandler

**Handle the RCC Clock Security System interrupt request.**

```c
void HAL_RCC_NMI_IRQHandler(void);
```

## Returns
None

## Notes from ST
- This API should be called under the NMI_Handler().

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
