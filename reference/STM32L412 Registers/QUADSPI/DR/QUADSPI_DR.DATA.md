---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 3416eafd4779
---
# QUADSPI_DR.DATA

**Data**

| | |
|---|---|
| Register | [[QUADSPI_DR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_DR_DATA`, `QUADSPI_DR_DATA_Msk`, `QUADSPI_DR_DATA_Pos` |

## In C
```c
uint32_t v = (QUADSPI->DR & QUADSPI_DR_DATA_Msk) >> QUADSPI_DR_DATA_Pos;  // read
QUADSPI->DR = (QUADSPI->DR & ~QUADSPI_DR_DATA_Msk) | (new_value << QUADSPI_DR_DATA_Pos);  // write
```

## Related
- [[QUADSPI_DR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
