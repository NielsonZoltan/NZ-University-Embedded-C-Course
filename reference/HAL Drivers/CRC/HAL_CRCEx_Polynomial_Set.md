---
tags: [reference, function, hal, module-crc]
status: stub
gen: ae5c1f39dce9
---
# HAL_CRCEx_Polynomial_Set

**Initialize the CRC polynomial if different from default one.**

```c
HAL_StatusTypeDef HAL_CRCEx_Polynomial_Set(CRC_HandleTypeDef *hcrc, uint32_t Pol, uint32_t PolyLength);
```

## Parameters
- `hcrc`: CRC handle
- `Pol`: CRC generating polynomial (7, 8, 16 or 32-bit long). This parameter is written in normal representation, e.g. for a polynomial of degree 7, X^7 + X^6 + X^5 + X^2 + 1 is written 0x65 for a polynomial of degree 16, X^16 + X^12 + X^5 + 1 is written 0x1021
- `PolyLength`: CRC polynomial length. This parameter can be one of the following values: CRC_POLYLENGTH_7B 7-bit long CRC (generating polynomial of degree 7) CRC_POLYLENGTH_8B 8-bit long CRC (generating polynomial of degree 8) CRC_POLYLENGTH_16B 16-bit long CRC (generating polynomial of degree 16) CRC_POLYLENGTH_32B 32-bit long CRC (generating polynomial of degree 32)

## Returns
HAL status

## Related
- [[HAL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_crc_ex.c`
