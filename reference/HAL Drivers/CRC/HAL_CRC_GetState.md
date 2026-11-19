---
tags: [reference, function, hal, module-crc]
status: stub
gen: efdf24b83699
---
# HAL_CRC_GetState

**Return the CRC handle state.**

```c
HAL_CRC_StateTypeDef HAL_CRC_GetState(const CRC_HandleTypeDef *hcrc);
```

## Parameters
- `hcrc`: CRC handle

## Returns
HAL state

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc.c`
