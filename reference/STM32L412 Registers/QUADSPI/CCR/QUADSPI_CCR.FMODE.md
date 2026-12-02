---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: d8d3218a1de9
---
# QUADSPI_CCR.FMODE

**Functional mode**

| | |
|---|---|
| Register | [[QUADSPI_CCR]] |
| Bits | `[27:26]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CCR_FMODE`, `QUADSPI_CCR_FMODE_Msk`, `QUADSPI_CCR_FMODE_Pos` |

## In C
```c
uint32_t v = (QUADSPI->CCR & QUADSPI_CCR_FMODE_Msk) >> QUADSPI_CCR_FMODE_Pos;  // read
QUADSPI->CCR = (QUADSPI->CCR & ~QUADSPI_CCR_FMODE_Msk) | (new_value << QUADSPI_CCR_FMODE_Pos);  // write
```

## Related
- [[QUADSPI_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
