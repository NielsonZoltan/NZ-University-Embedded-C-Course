---
tags: [reference, register, stm32l412, opamp]
status: stub
gen: a7b3a75e572d
---
# OPAMP_OPAMP2_LPOTR

**OPAMP2 offset trimming register in low-power mode**

| | |
|---|---|
| Peripheral | [[STM32L412 OPAMP|OPAMP]] |
| Offset | `0x018` |
| Address | OPAMP: `0x40007818` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:8] | [[OPAMP_OPAMP2_LPOTR.TRIMLPOFFSETP|TRIMLPOFFSETP]] | read-write | Trim for PMOS differential pairs |
| [4:0] | [[OPAMP_OPAMP2_LPOTR.TRIMLPOFFSETN|TRIMLPOFFSETN]] | read-write | Trim for NMOS differential pairs |

## Related
- [[STM32L412 OPAMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
