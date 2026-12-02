---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: b0b0914a35d6
---
# HAL_SMARTCARDEx_BlockLength_Config

**Update on the fly the SMARTCARD block length in RTOR register.**

```c
void HAL_SMARTCARDEx_BlockLength_Config(SMARTCARD_HandleTypeDef *hsmartcard, uint8_t BlockLength);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.
- `BlockLength`: SMARTCARD block length (8-bit long at most)

## Returns
None

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard_ex.c`
