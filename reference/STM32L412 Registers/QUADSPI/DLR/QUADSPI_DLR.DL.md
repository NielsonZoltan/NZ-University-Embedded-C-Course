---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: c405820ffe73
---
# QUADSPI_DLR.DL

**Data length**

| | |
|---|---|
| Register | [[QUADSPI_DLR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_DLR_DL`, `QUADSPI_DLR_DL_Msk`, `QUADSPI_DLR_DL_Pos` |

## In C
```c
uint32_t v = (QUADSPI->DLR & QUADSPI_DLR_DL_Msk) >> QUADSPI_DLR_DL_Pos;  // read
QUADSPI->DLR = (QUADSPI->DLR & ~QUADSPI_DLR_DL_Msk) | (new_value << QUADSPI_DLR_DL_Pos);  // write
```

## Related
- [[QUADSPI_DLR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
