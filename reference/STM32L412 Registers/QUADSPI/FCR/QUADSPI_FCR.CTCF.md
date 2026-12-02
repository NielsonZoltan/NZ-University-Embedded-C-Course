---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 6533bfa956b0
---
# QUADSPI_FCR.CTCF

**Clear transfer complete flag**

| | |
|---|---|
| Register | [[QUADSPI_FCR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_FCR_CTCF`, `QUADSPI_FCR_CTCF_Msk`, `QUADSPI_FCR_CTCF_Pos` |

## In C
```c
QUADSPI->FCR |= QUADSPI_FCR_CTCF;    // set
QUADSPI->FCR &= ~QUADSPI_FCR_CTCF;   // clear
if (QUADSPI->FCR & QUADSPI_FCR_CTCF) { }  // test
```

## Related
- [[QUADSPI_FCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
