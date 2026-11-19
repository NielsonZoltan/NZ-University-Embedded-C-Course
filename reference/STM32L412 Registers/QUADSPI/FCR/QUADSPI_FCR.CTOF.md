---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: b4abd38518e1
---
# QUADSPI_FCR.CTOF

**Clear timeout flag**

| | |
|---|---|
| Register | [[QUADSPI_FCR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_FCR_CTOF`, `QUADSPI_FCR_CTOF_Msk`, `QUADSPI_FCR_CTOF_Pos` |

## In C
```c
QUADSPI->FCR |= QUADSPI_FCR_CTOF;    // set
QUADSPI->FCR &= ~QUADSPI_FCR_CTOF;   // clear
if (QUADSPI->FCR & QUADSPI_FCR_CTOF) { }  // test
```

## Related
- [[QUADSPI_FCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
