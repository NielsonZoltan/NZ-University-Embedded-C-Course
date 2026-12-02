---
tags: [reference, peripheral, stm32l412, crs]
status: stub
gen: 2aaf134d92c1
---
# STM32L412 CRS

**Clock recovery system** (CRS)

| | |
|---|---|
| Base address | `0x40006000` |
| Group | CRS |
| Interrupts | [[CRS_IRQn]] |
| In C (CMSIS) | `CRS->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[CRS_CR|CR]] | control register | `0x00002000` |
| `+0x004` | [[CRS_CFGR|CFGR]] | configuration register | `0x2022BB7F` |
| `+0x008` | [[CRS_ISR|ISR]] | interrupt and status register | `0x00000000` |
| `+0x00C` | [[CRS_ICR|ICR]] | interrupt flag clear register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Clock Recovery System]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
