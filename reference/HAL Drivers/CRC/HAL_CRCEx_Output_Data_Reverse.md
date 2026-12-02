---
tags: [reference, function, hal, module-crc]
status: stub
gen: e81474535f87
---
# HAL_CRCEx_Output_Data_Reverse

**Set the Reverse Output data mode.**

```c
HAL_StatusTypeDef HAL_CRCEx_Output_Data_Reverse(CRC_HandleTypeDef *hcrc, uint32_t OutputReverseMode);
```

## Parameters
- `hcrc`: CRC handle
- `OutputReverseMode`: Output Data inversion mode. This parameter can be one of the following values: CRC_OUTPUTDATA_INVERSION_DISABLE no CRC inversion (default value) CRC_OUTPUTDATA_INVERSION_ENABLE bit-level inversion (e.g. for a 8-bit CRC: 0xB5 becomes 0xAD)

## Returns
HAL status

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc_ex.c`
