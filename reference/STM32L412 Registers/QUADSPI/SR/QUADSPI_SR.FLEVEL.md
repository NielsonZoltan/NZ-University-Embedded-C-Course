---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 9ad8ff26346d
---
# QUADSPI_SR.FLEVEL

**FIFO level**

| | |
|---|---|
| Register | [[QUADSPI_SR]] |
| Bits | `[12:8]` (5 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_SR_FLEVEL`, `QUADSPI_SR_FLEVEL_Msk`, `QUADSPI_SR_FLEVEL_Pos` |

## In C
```c
uint32_t v = (QUADSPI->SR & QUADSPI_SR_FLEVEL_Msk) >> QUADSPI_SR_FLEVEL_Pos;  // read
QUADSPI->SR = (QUADSPI->SR & ~QUADSPI_SR_FLEVEL_Msk) | (new_value << QUADSPI_SR_FLEVEL_Pos);  // write
```

## Related
- [[QUADSPI_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
