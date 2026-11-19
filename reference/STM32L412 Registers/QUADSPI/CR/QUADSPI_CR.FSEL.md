---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: c50ce163488f
---
# QUADSPI_CR.FSEL

**Flash memory selection**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_FSEL`, `QUADSPI_CR_FSEL_Msk`, `QUADSPI_CR_FSEL_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_FSEL;    // set
QUADSPI->CR &= ~QUADSPI_CR_FSEL;   // clear
if (QUADSPI->CR & QUADSPI_CR_FSEL) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
