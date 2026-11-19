---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 3633efbd37af
---
# QUADSPI_ABR.ALTERNATE

**ALTERNATE**

| | |
|---|---|
| Register | [[QUADSPI_ABR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_ABR_ALTERNATE`, `QUADSPI_ABR_ALTERNATE_Msk`, `QUADSPI_ABR_ALTERNATE_Pos` |

## In C
```c
uint32_t v = (QUADSPI->ABR & QUADSPI_ABR_ALTERNATE_Msk) >> QUADSPI_ABR_ALTERNATE_Pos;  // read
QUADSPI->ABR = (QUADSPI->ABR & ~QUADSPI_ABR_ALTERNATE_Msk) | (new_value << QUADSPI_ABR_ALTERNATE_Pos);  // write
```

## Related
- [[QUADSPI_ABR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
