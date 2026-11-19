---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 17f28a2f1f6f
---
# QUADSPI_PIR.INTERVAL

**Polling interval**

| | |
|---|---|
| Register | [[QUADSPI_PIR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_PIR_INTERVAL`, `QUADSPI_PIR_INTERVAL_Msk`, `QUADSPI_PIR_INTERVAL_Pos` |

## In C
```c
uint32_t v = (QUADSPI->PIR & QUADSPI_PIR_INTERVAL_Msk) >> QUADSPI_PIR_INTERVAL_Pos;  // read
QUADSPI->PIR = (QUADSPI->PIR & ~QUADSPI_PIR_INTERVAL_Msk) | (new_value << QUADSPI_PIR_INTERVAL_Pos);  // write
```

## Related
- [[QUADSPI_PIR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
