---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 8b522a9bfbbf
---
# HAL_PCD_EP_GetRxCount

**Get Received Data Size**

```c
uint32_t HAL_PCD_EP_GetRxCount(PCD_HandleTypeDef const *hpcd, uint8_t ep_addr);
```

## Parameters
- `hpcd`: PCD handle
- `ep_addr`: endpoint address

## Returns
Data Size

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
