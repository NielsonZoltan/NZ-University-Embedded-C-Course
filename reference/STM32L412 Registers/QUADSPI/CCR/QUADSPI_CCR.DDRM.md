---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: d1db41cc0b56
---
# QUADSPI_CCR.DDRM

**Double data rate mode**

| | |
|---|---|
| Register | [[QUADSPI_CCR]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CCR_DDRM`, `QUADSPI_CCR_DDRM_Msk`, `QUADSPI_CCR_DDRM_Pos` |

## In C
```c
QUADSPI->CCR |= QUADSPI_CCR_DDRM;    // set
QUADSPI->CCR &= ~QUADSPI_CCR_DDRM;   // clear
if (QUADSPI->CCR & QUADSPI_CCR_DDRM) { }  // test
```

## Related
- [[QUADSPI_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
