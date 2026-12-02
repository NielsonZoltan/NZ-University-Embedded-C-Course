---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 200384ac664c
---
# HAL_PCDEx_BCD_Callback

**Send BatteryCharging message to user layer callback.**

```c
void HAL_PCDEx_BCD_Callback(PCD_HandleTypeDef *hpcd, PCD_BCD_MsgTypeDef msg);
```

## Parameters
- `hpcd`: PCD handle
- `msg`: LPM message

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd_ex.c`
