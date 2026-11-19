---
tags: [reference, register, stm32l412, opamp]
status: stub
gen: 7aaecdaf25db
---
# OPAMP_OPAMP1_OTR

**OPAMP1 offset trimming register in normal mode**

| | |
|---|---|
| Peripheral | [[STM32L412 OPAMP|OPAMP]] |
| Offset | `0x004` |
| Address | OPAMP: `0x40007804` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:8] | [[OPAMP_OPAMP1_OTR.TRIMOFFSETP|TRIMOFFSETP]] | read-write | Trim for PMOS differential pairs |
| [4:0] | [[OPAMP_OPAMP1_OTR.TRIMOFFSETN|TRIMOFFSETN]] | read-write | Trim for NMOS differential pairs |

## Related
- [[STM32L412 OPAMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
