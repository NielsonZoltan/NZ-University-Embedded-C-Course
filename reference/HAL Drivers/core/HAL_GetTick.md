---
tags: [reference, function, hal, module-core]
status: stub
gen: 87bfa12c5b7f
---
# HAL_GetTick

**Provide a tick value in millisecond.**

```c
uint32_t HAL_GetTick(void);
```

## Returns
tick value

## Notes from ST
- This function is declared as __weak to be overwritten in case of other implementations in user file.

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
