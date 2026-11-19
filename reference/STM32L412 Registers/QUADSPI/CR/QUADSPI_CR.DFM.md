---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 99da3d79e21c
---
# QUADSPI_CR.DFM

**Dual-flash mode**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_DFM`, `QUADSPI_CR_DFM_Msk`, `QUADSPI_CR_DFM_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_DFM;    // set
QUADSPI->CR &= ~QUADSPI_CR_DFM;   // clear
if (QUADSPI->CR & QUADSPI_CR_DFM) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
