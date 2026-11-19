---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 092201eabdb8
---
# QUADSPI_SR.TOF

**Timeout flag**

| | |
|---|---|
| Register | [[QUADSPI_SR]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_SR_TOF`, `QUADSPI_SR_TOF_Msk`, `QUADSPI_SR_TOF_Pos` |

## In C
```c
QUADSPI->SR |= QUADSPI_SR_TOF;    // set
QUADSPI->SR &= ~QUADSPI_SR_TOF;   // clear
if (QUADSPI->SR & QUADSPI_SR_TOF) { }  // test
```

## Related
- [[QUADSPI_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
