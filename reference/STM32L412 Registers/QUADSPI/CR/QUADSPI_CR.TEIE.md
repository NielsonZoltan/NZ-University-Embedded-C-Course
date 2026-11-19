---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: e0874b7d8b5a
---
# QUADSPI_CR.TEIE

**Transfer error interrupt enable**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_TEIE`, `QUADSPI_CR_TEIE_Msk`, `QUADSPI_CR_TEIE_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_TEIE;    // set
QUADSPI->CR &= ~QUADSPI_CR_TEIE;   // clear
if (QUADSPI->CR & QUADSPI_CR_TEIE) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
