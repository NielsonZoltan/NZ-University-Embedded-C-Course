---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: e99fc606c1d9
---
# QUADSPI_CR.DMAEN

**DMA enable**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_DMAEN`, `QUADSPI_CR_DMAEN_Msk`, `QUADSPI_CR_DMAEN_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_DMAEN;    // set
QUADSPI->CR &= ~QUADSPI_CR_DMAEN;   // clear
if (QUADSPI->CR & QUADSPI_CR_DMAEN) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
