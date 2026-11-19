---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: 44f46f54602a
---
# QUADSPI_PSMAR

**polling status match register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x028` |
| Address | QUADSPI: `0xA0001028` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->PSMAR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[QUADSPI_PSMAR.MATCH|MATCH]] | read-write | Status match |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
