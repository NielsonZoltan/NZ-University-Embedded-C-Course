---
tags: [reference, function, hal, module-pcd]
status: stub
gen: e043bedda637
---
# HAL_PCD_EP_DB_Receive

**Manage double buffer bulk out transaction from ISR**

```c
static uint16_t HAL_PCD_EP_DB_Receive(PCD_HandleTypeDef *hpcd, PCD_EPTypeDef *ep, uint16_t wEPVal);
```

## Parameters
- `hpcd`: PCD handle
- `ep`: current endpoint handle
- `wEPVal`: Last snapshot of EPRx register value taken in ISR

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
