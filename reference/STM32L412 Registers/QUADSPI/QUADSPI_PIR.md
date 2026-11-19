---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: b0814e9f8ca7
---
# QUADSPI_PIR

**polling interval register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x02C` |
| Address | QUADSPI: `0xA000102C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->PIR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[QUADSPI_PIR.INTERVAL|INTERVAL]] | read-write | Polling interval |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
