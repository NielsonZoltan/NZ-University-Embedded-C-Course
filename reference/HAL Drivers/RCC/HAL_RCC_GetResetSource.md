---
tags: [reference, function, hal, module-rcc]
status: stub
gen: ec3b4675b5b4
---
# HAL_RCC_GetResetSource

**Get and clear reset flags**

```c
uint32_t HAL_RCC_GetResetSource(void);
```

## Parameters
- `None`: 

## Returns
can be a combination of @ref RCC_Reset_Flag

## Notes from ST
- Once reset flags are retrieved, this API is clearing them in order to isolate next reset reason.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
