---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 15b0cbd9cc98
---
# QUADSPI_CCR.DHHC

**DDR hold**

| | |
|---|---|
| Register | [[QUADSPI_CCR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CCR_DHHC`, `QUADSPI_CCR_DHHC_Msk`, `QUADSPI_CCR_DHHC_Pos` |

## In C
```c
QUADSPI->CCR |= QUADSPI_CCR_DHHC;    // set
QUADSPI->CCR &= ~QUADSPI_CCR_DHHC;   // clear
if (QUADSPI->CCR & QUADSPI_CCR_DHHC) { }  // test
```

## Related
- [[QUADSPI_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
