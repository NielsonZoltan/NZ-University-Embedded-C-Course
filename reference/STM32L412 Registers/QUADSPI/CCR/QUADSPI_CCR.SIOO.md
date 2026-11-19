---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: b6061a80d82b
---
# QUADSPI_CCR.SIOO

**Send instruction only once mode**

| | |
|---|---|
| Register | [[QUADSPI_CCR]] |
| Bits | `[28]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CCR_SIOO`, `QUADSPI_CCR_SIOO_Msk`, `QUADSPI_CCR_SIOO_Pos` |

## In C
```c
QUADSPI->CCR |= QUADSPI_CCR_SIOO;    // set
QUADSPI->CCR &= ~QUADSPI_CCR_SIOO;   // clear
if (QUADSPI->CCR & QUADSPI_CCR_SIOO) { }  // test
```

## Related
- [[QUADSPI_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
