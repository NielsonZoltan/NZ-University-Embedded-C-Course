---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 1d91b4236b07
---
# QUADSPI_AR.ADDRESS

**Address**

| | |
|---|---|
| Register | [[QUADSPI_AR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_AR_ADDRESS`, `QUADSPI_AR_ADDRESS_Msk`, `QUADSPI_AR_ADDRESS_Pos` |

## In C
```c
uint32_t v = (QUADSPI->AR & QUADSPI_AR_ADDRESS_Msk) >> QUADSPI_AR_ADDRESS_Pos;  // read
QUADSPI->AR = (QUADSPI->AR & ~QUADSPI_AR_ADDRESS_Msk) | (new_value << QUADSPI_AR_ADDRESS_Pos);  // write
```

## Related
- [[QUADSPI_AR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
