---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 157b5890e495
---
# QUADSPI_DCR.FSIZE

**FLASH memory size**

| | |
|---|---|
| Register | [[QUADSPI_DCR]] |
| Bits | `[20:16]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_DCR_FSIZE`, `QUADSPI_DCR_FSIZE_Msk`, `QUADSPI_DCR_FSIZE_Pos` |

## In C
```c
uint32_t v = (QUADSPI->DCR & QUADSPI_DCR_FSIZE_Msk) >> QUADSPI_DCR_FSIZE_Pos;  // read
QUADSPI->DCR = (QUADSPI->DCR & ~QUADSPI_DCR_FSIZE_Msk) | (new_value << QUADSPI_DCR_FSIZE_Pos);  // write
```

## Related
- [[QUADSPI_DCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
