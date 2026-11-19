---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 966960bed71f
---
# QUADSPI_LPTR.TIMEOUT

**Timeout period**

| | |
|---|---|
| Register | [[QUADSPI_LPTR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_LPTR_TIMEOUT`, `QUADSPI_LPTR_TIMEOUT_Msk`, `QUADSPI_LPTR_TIMEOUT_Pos` |

## In C
```c
uint32_t v = (QUADSPI->LPTR & QUADSPI_LPTR_TIMEOUT_Msk) >> QUADSPI_LPTR_TIMEOUT_Pos;  // read
QUADSPI->LPTR = (QUADSPI->LPTR & ~QUADSPI_LPTR_TIMEOUT_Msk) | (new_value << QUADSPI_LPTR_TIMEOUT_Pos);  // write
```

## Related
- [[QUADSPI_LPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
