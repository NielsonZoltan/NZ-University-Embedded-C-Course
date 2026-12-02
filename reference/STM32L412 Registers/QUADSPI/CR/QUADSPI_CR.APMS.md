---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 3de6ac4a6739
---
# QUADSPI_CR.APMS

**Automatic poll mode stop**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_APMS`, `QUADSPI_CR_APMS_Msk`, `QUADSPI_CR_APMS_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_APMS;    // set
QUADSPI->CR &= ~QUADSPI_CR_APMS;   // clear
if (QUADSPI->CR & QUADSPI_CR_APMS) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
