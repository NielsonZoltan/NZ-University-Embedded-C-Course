---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 354f4f8c6918
---
# QUADSPI_SR.FTF

**FIFO threshold flag**

| | |
|---|---|
| Register | [[QUADSPI_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_SR_FTF`, `QUADSPI_SR_FTF_Msk`, `QUADSPI_SR_FTF_Pos` |

## In C
```c
QUADSPI->SR |= QUADSPI_SR_FTF;    // set
QUADSPI->SR &= ~QUADSPI_SR_FTF;   // clear
if (QUADSPI->SR & QUADSPI_SR_FTF) { }  // test
```

## Related
- [[QUADSPI_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
