---
tags: [reference, function, hal, module-pcd]
status: stub
gen: bd78534d49bd
---
# HAL_PCDEx_SetRxFiFo

**Set Rx FIFO**

```c
HAL_StatusTypeDef HAL_PCDEx_SetRxFiFo(PCD_HandleTypeDef *hpcd, uint16_t size);
```

## Parameters
- `hpcd`: PCD handle
- `size`: Size of Rx fifo

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd_ex.c`
