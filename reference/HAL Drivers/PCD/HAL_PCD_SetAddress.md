---
tags: [reference, function, hal, module-pcd]
status: stub
gen: e2ccdea7be5e
---
# HAL_PCD_SetAddress

**Set the USB Device address.**

```c
HAL_StatusTypeDef HAL_PCD_SetAddress(PCD_HandleTypeDef *hpcd, uint8_t address);
```

## Parameters
- `hpcd`: PCD handle
- `address`: new device address

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
