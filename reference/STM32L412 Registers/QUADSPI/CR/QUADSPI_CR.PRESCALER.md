---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: cb2c480c9d16
---
# QUADSPI_CR.PRESCALER

**Clock prescaler**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[31:24]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_PRESCALER`, `QUADSPI_CR_PRESCALER_Msk`, `QUADSPI_CR_PRESCALER_Pos` |

## In C
```c
uint32_t v = (QUADSPI->CR & QUADSPI_CR_PRESCALER_Msk) >> QUADSPI_CR_PRESCALER_Pos;  // read
QUADSPI->CR = (QUADSPI->CR & ~QUADSPI_CR_PRESCALER_Msk) | (new_value << QUADSPI_CR_PRESCALER_Pos);  // write
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
