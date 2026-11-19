---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 59ff55cc1bce
---
# QUADSPI_CR.ABORT

**Abort request**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_ABORT`, `QUADSPI_CR_ABORT_Msk`, `QUADSPI_CR_ABORT_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_ABORT;    // set
QUADSPI->CR &= ~QUADSPI_CR_ABORT;   // clear
if (QUADSPI->CR & QUADSPI_CR_ABORT) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
