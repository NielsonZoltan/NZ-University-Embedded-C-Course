---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: aef573083b79
---
# QUADSPI_CR.PMM

**Polling match mode**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_PMM`, `QUADSPI_CR_PMM_Msk`, `QUADSPI_CR_PMM_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_PMM;    // set
QUADSPI->CR &= ~QUADSPI_CR_PMM;   // clear
if (QUADSPI->CR & QUADSPI_CR_PMM) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
