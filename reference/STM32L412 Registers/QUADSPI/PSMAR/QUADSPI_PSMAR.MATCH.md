---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: d1e3f03ec0a8
---
# QUADSPI_PSMAR.MATCH

**Status match**

| | |
|---|---|
| Register | [[QUADSPI_PSMAR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_PSMAR_MATCH`, `QUADSPI_PSMAR_MATCH_Msk`, `QUADSPI_PSMAR_MATCH_Pos` |

## In C
```c
uint32_t v = (QUADSPI->PSMAR & QUADSPI_PSMAR_MATCH_Msk) >> QUADSPI_PSMAR_MATCH_Pos;  // read
QUADSPI->PSMAR = (QUADSPI->PSMAR & ~QUADSPI_PSMAR_MATCH_Msk) | (new_value << QUADSPI_PSMAR_MATCH_Pos);  // write
```

## Related
- [[QUADSPI_PSMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
