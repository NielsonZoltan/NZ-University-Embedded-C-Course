---
tags: [reference, function, hal, module-crc]
status: stub
gen: 6063563f80b2
---
# HAL_CRC_Accumulate

**Compute the 7, 8, 16 or 32-bit CRC value of an 8, 16 or 32-bit data buffer starting with the previously computed CRC as initialization value.**

```c
uint32_t HAL_CRC_Accumulate(CRC_HandleTypeDef *hcrc, const uint32_t pBuffer[], uint32_t BufferLength);
```

## Parameters
- `hcrc`: CRC handle
- `pBuffer`: pointer to the input data buffer, exact input data format is provided by hcrc->InputDataFormat.
- `BufferLength`: input data buffer length (number of bytes if pBuffer type is * uint8_t, number of half-words if pBuffer type is * uint16_t, number of words if pBuffer type is * uint32_t).

## Returns
uint32_t CRC (returned value LSBs for CRC shorter than 32 bits)

## Notes from ST
- By default, the API expects a uint32_t pointer as input buffer parameter. Input buffer pointers with other types simply need to be cast in uint32_t and the API will internally adjust its input data processing based on the handle field hcrc->InputDataFormat.

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc.c`
