---
tags: [reference, peripheral, stm32l412, opamp]
status: stub
gen: c746a8dc215c
---
# STM32L412 OPAMP

**Operational amplifiers** (OPAMP)

| | |
|---|---|
| Base address | `0x40007800` |
| Group | OPAMP |
| In C (CMSIS) | `OPAMP->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[OPAMP_OPAMP1_CSR|OPAMP1_CSR]] | OPAMP1 control/status register | `0x00000000` |
| `+0x004` | [[OPAMP_OPAMP1_OTR|OPAMP1_OTR]] | OPAMP1 offset trimming register in normal mode | `0x00000000` |
| `+0x008` | [[OPAMP_OPAMP1_LPOTR|OPAMP1_LPOTR]] | OPAMP1 offset trimming register in low-power mode | `0x00000000` |
| `+0x010` | [[OPAMP_OPAMP2_CSR|OPAMP2_CSR]] | OPAMP2 control/status register | `0x00000000` |
| `+0x014` | [[OPAMP_OPAMP2_OTR|OPAMP2_OTR]] | OPAMP2 offset trimming register in normal mode | `0x00000000` |
| `+0x018` | [[OPAMP_OPAMP2_LPOTR|OPAMP2_LPOTR]] | OPAMP2 offset trimming register in low-power mode | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Op-Amp Peripheral]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
