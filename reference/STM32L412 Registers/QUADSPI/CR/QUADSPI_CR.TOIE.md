---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 236179ca09f9
---
# QUADSPI_CR.TOIE

**TimeOut interrupt enable**

| | |
|---|---|
| Register | [[QUADSPI_CR]] |
| Bits | `[20]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_CR_TOIE`, `QUADSPI_CR_TOIE_Msk`, `QUADSPI_CR_TOIE_Pos` |

## In C
```c
QUADSPI->CR |= QUADSPI_CR_TOIE;    // set
QUADSPI->CR &= ~QUADSPI_CR_TOIE;   // clear
if (QUADSPI->CR & QUADSPI_CR_TOIE) { }  // test
```

## Related
- [[QUADSPI_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
