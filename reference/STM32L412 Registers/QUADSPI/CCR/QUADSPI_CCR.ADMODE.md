---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 27d882eed9b3
---
# QUADSPI_CCR.ADMODE

**Address mode**

| | |
|---|---|
| Register | [[QUADSPI_CCR]] |
| Bits | `[11:10]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CCR_ADMODE`, `QUADSPI_CCR_ADMODE_Msk`, `QUADSPI_CCR_ADMODE_Pos` |

## In C
```c
uint32_t v = (QUADSPI->CCR & QUADSPI_CCR_ADMODE_Msk) >> QUADSPI_CCR_ADMODE_Pos;  // read
QUADSPI->CCR = (QUADSPI->CCR & ~QUADSPI_CCR_ADMODE_Msk) | (new_value << QUADSPI_CCR_ADMODE_Pos);  // write
```

## Related
- [[QUADSPI_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
