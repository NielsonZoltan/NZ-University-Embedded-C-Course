---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 4c8de0626e47
---
# HAL_PCD_EP_Open

**Open and configure an endpoint.**

```c
HAL_StatusTypeDef HAL_PCD_EP_Open(PCD_HandleTypeDef *hpcd, uint8_t ep_addr, uint16_t ep_mps, uint8_t ep_type);
```

## Parameters
- `hpcd`: PCD handle
- `ep_addr`: endpoint address
- `ep_mps`: endpoint max packet size
- `ep_type`: endpoint type

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
