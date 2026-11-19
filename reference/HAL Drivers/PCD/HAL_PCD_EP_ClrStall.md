---
tags: [reference, function, hal, module-pcd]
status: stub
gen: ad53716fcc33
---
# HAL_PCD_EP_ClrStall

**Clear a STALL condition over in an endpoint**

```c
HAL_StatusTypeDef HAL_PCD_EP_ClrStall(PCD_HandleTypeDef *hpcd, uint8_t ep_addr);
```

## Parameters
- `hpcd`: PCD handle
- `ep_addr`: endpoint address

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
