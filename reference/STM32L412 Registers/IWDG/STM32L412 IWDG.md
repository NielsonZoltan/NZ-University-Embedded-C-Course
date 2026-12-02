---
tags: [reference, peripheral, stm32l412, iwdg]
status: stub
gen: d32106c29e8e
---
# STM32L412 IWDG

**Independent watchdog** (IWDG)

| | |
|---|---|
| Base address | `0x40003000` |
| Group | IWDG |
| In C (CMSIS) | `IWDG->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[IWDG_KR|KR]] | Key register | `0x00000000` |
| `+0x004` | [[IWDG_PR|PR]] | Prescaler register | `0x00000000` |
| `+0x008` | [[IWDG_RLR|RLR]] | Reload register | `0x00000FFF` |
| `+0x00C` | [[IWDG_SR|SR]] | Status register | `0x00000000` |
| `+0x010` | [[IWDG_WINR|WINR]] | Window register | `0x00000FFF` |

## Related
- [[STM32L412 Register Map]]
- [[Independent Watchdog]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
