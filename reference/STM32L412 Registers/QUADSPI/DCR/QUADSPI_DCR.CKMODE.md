---
tags: [reference, bitfield, stm32l412, quadspi]
status: stub
gen: 50340f69dd47
---
# QUADSPI_DCR.CKMODE

**Mode 0 / mode 3**

| | |
|---|---|
| Register | [[QUADSPI_DCR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `QUADSPI_DCR_CKMODE`, `QUADSPI_DCR_CKMODE_Msk`, `QUADSPI_DCR_CKMODE_Pos` |

## In C
```c
QUADSPI->DCR |= QUADSPI_DCR_CKMODE;    // set
QUADSPI->DCR &= ~QUADSPI_DCR_CKMODE;   // clear
if (QUADSPI->DCR & QUADSPI_DCR_CKMODE) { }  // test
```

## Related
- [[QUADSPI_DCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
