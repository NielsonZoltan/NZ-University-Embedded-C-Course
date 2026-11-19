---
tags: [reference, function, hal, module-crc]
status: stub
gen: 68ad4469e894
---
# HAL_CRC_Init

**Initialize the CRC according to the specified parameters in the CRC_InitTypeDef and create the associated handle.**

```c
HAL_StatusTypeDef HAL_CRC_Init(CRC_HandleTypeDef *hcrc);
```

## Parameters
- `hcrc`: CRC handle

## Returns
HAL status

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc.c`
