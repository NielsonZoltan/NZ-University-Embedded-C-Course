---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 5c3ff1646808
---
# HAL_PCD_EP_Transmit

**Send an amount of data**

```c
HAL_StatusTypeDef HAL_PCD_EP_Transmit(PCD_HandleTypeDef *hpcd, uint8_t ep_addr, uint8_t *pBuf, uint32_t len);
```

## Parameters
- `hpcd`: PCD handle
- `ep_addr`: endpoint address
- `pBuf`: pointer to the transmission buffer
- `len`: amount of data to be sent

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
