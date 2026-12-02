---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: a4ea8f7da277
---
# QUADSPI_CR.EN

**Enable**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_EN`, `QUADSPI_CR_EN_Msk`, `QUADSPI_CR_EN_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_EN;    // set
QUADSPI->CR &= ~QUADSPI_CR_EN;   // clear
if (QUADSPI->CR & QUADSPI_CR_EN) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
