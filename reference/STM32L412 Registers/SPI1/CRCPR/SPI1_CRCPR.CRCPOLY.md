---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: fb0353a2eab6
---
# SPI1_CRCPR.CRCPOLY

**CRC polynomial register**

| | |
|---|---|
| Register | [[SPI1_CRCPR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `7` (`0x7`) |
| CMSIS macros | `SPI_CRCPR_CRCPOLY`, `SPI_CRCPR_CRCPOLY_Msk`, `SPI_CRCPR_CRCPOLY_Pos` |

## In C
```c
uint32_t v = (SPI1->CRCPR & SPI_CRCPR_CRCPOLY_Msk) >> SPI_CRCPR_CRCPOLY_Pos;  // read
SPI1->CRCPR = (SPI1->CRCPR & ~SPI_CRCPR_CRCPOLY_Msk) | (new_value << SPI_CRCPR_CRCPOLY_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_GetCRCPolynomial]], [[LL_SPI_SetCRCPolynomial]]

## Related
- [[SPI1_CRCPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
