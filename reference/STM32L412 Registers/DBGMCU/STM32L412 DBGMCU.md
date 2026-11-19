---
tags: [reference, peripheral, stm32l412, dbgmcu]
status: stub
gen: de28dc5e17b8
---
# STM32L412 DBGMCU

**MCU debug component** (DBGMCU)

| | |
|---|---|
| Base address | `0xE0042000` |
| Group | DBGMCU |
| In C (CMSIS) | `DBGMCU->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[DBGMCU_IDCODE|IDCODE]] | DBGMCU_IDCODE | `0x00000000` |
| `+0x004` | [[DBGMCU_CR|CR]] | Debug MCU configuration register | `0x00000000` |
| `+0x008` | [[DBGMCU_APB1FZR1|APB1FZR1]] | Debug MCU APB1 freeze register1 | `0x00000000` |
| `+0x00C` | [[DBGMCU_APB1FZR2|APB1FZR2]] | Debug MCU APB1 freeze register 2 | `0x00000000` |
| `+0x010` | [[DBGMCU_APB2FZR|APB2FZR]] | Debug MCU APB2 freeze register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Debug MCU Configuration]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
