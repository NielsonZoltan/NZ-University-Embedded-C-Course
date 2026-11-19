---
tags: [reference, register, stm32l412, crc]
status: stub
gen: 4f73fa68369b
---
# CRC_INIT

**Initial CRC value**

| | |
|---|---|
| Peripheral | [[STM32L412 CRC|CRC]] |
| Offset | `0x010` |
| Address | CRC: `0x40023010` |
| Reset value | `0xFFFFFFFF` |
| Access | read-write |
| In C (CMSIS) | `CRC->INIT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[CRC_INIT.CRC_INIT|CRC_INIT]] | read-write | Programmable initial CRC value |

## Driver functions that use it
[[LL_CRC_GetInitialData]], [[LL_CRC_SetInitialData]]

## Related
- [[STM32L412 CRC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
