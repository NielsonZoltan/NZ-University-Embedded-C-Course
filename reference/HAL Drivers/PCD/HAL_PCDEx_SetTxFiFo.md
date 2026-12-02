---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 6eab20df5d3c
---
# HAL_PCDEx_SetTxFiFo

**Set Tx FIFO**

```c
HAL_StatusTypeDef HAL_PCDEx_SetTxFiFo(PCD_HandleTypeDef *hpcd, uint8_t fifo, uint16_t size);
```

## Parameters
- `hpcd`: PCD handle
- `fifo`: The number of Tx fifo
- `size`: Fifo size

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd_ex.c`
