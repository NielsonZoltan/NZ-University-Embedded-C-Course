---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 8e7c95bdb16b
---
# QUADSPI_SR.TEF

**Transfer error flag**

| | |
|---|---|
| Register | [[QUADSPI_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_SR_TEF`, `QUADSPI_SR_TEF_Msk`, `QUADSPI_SR_TEF_Pos` |

## In C
```c
QUADSPI->SR |= QUADSPI_SR_TEF;    // set
QUADSPI->SR &= ~QUADSPI_SR_TEF;   // clear
if (QUADSPI->SR & QUADSPI_SR_TEF) { }  // test
```

## Related
- [[QUADSPI_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
