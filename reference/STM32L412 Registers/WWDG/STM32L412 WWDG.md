---
tags: [reference, peripheral, stm32l412, wwdg]
status: stub
gen: 8848f40b02fc
---
# STM32L412 WWDG

**System window watchdog** (WWDG)

| | |
|---|---|
| Base address | `0x40002C00` |
| Group | WWDG |
| Interrupts | [[WWDG_IRQn]] |
| In C (CMSIS) | `WWDG->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[WWDG_CR|CR]] | Control register | `0x0000007F` |
| `+0x004` | [[WWDG_CFR|CFR]] | Configuration register | `0x0000007F` |
| `+0x008` | [[WWDG_SR|SR]] | Status register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Window Watchdog]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
