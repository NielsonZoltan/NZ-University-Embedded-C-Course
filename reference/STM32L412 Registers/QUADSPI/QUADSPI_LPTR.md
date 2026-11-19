---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: 03353c8a022d
---
# QUADSPI_LPTR

**low-power timeout register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x030` |
| Address | QUADSPI: `0xA0001030` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->LPTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[QUADSPI_LPTR.TIMEOUT|TIMEOUT]] | read-write | Timeout period |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
