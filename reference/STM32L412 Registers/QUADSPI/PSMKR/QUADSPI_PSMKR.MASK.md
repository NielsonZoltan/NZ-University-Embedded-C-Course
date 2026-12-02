---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: c48558118f49
---
# QUADSPI_PSMKR.MASK

**Status mask**

| | |
|---|---|
| Register | [[QUADSPI_PSMKR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_PSMKR_MASK`, `QUADSPI_PSMKR_MASK_Msk`, `QUADSPI_PSMKR_MASK_Pos` |

## In C
```c
uint32_t v = (QUADSPI->PSMKR & QUADSPI_PSMKR_MASK_Msk) >> QUADSPI_PSMKR_MASK_Pos;  // read
QUADSPI->PSMKR = (QUADSPI->PSMKR & ~QUADSPI_PSMKR_MASK_Msk) | (new_value << QUADSPI_PSMKR_MASK_Pos);  // write
```

## Related
- [[QUADSPI_PSMKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
