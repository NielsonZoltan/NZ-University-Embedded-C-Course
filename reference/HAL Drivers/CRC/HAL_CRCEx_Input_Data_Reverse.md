---
tags: [reference, function, hal, module-crc]
status: stub
gen: 37be679ee668
---
# HAL_CRCEx_Input_Data_Reverse

**Set the Reverse Input data mode.**

```c
HAL_StatusTypeDef HAL_CRCEx_Input_Data_Reverse(CRC_HandleTypeDef *hcrc, uint32_t InputReverseMode);
```

## Parameters
- `hcrc`: CRC handle
- `InputReverseMode`: Input Data inversion mode. This parameter can be one of the following values: CRC_INPUTDATA_INVERSION_NONE no change in bit order (default value) CRC_INPUTDATA_INVERSION_BYTE Byte-wise bit reversal CRC_INPUTDATA_INVERSION_HALFWORD HalfWord-wise bit reversal CRC_INPUTDATA_INVERSION_WORD Word-wise bit reversal

## Returns
HAL status

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc_ex.c`
