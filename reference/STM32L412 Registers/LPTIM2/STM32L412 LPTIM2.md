---
tags: [reference, peripheral, stm32l412, lptim]
status: stub
gen: 242279511043
---
# STM32L412 LPTIM2

**Low power timer** (LPTIM2)

| | |
|---|---|
| Base address | `0x40009400` |
| Group | LPTIM |
| Same registers as | [[STM32L412 LPTIM1|LPTIM1]] |
| Interrupts | [[LPTIM1_IRQn]] |
| In C (CMSIS) | `LPTIM2->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[LPTIM1_ISR|ISR]] | Interrupt and Status Register | `0x00000000` |
| `+0x004` | [[LPTIM1_ICR|ICR]] | Interrupt Clear Register | `0x00000000` |
| `+0x008` | [[LPTIM1_IER|IER]] | Interrupt Enable Register | `0x00000000` |
| `+0x00C` | [[LPTIM1_CFGR|CFGR]] | Configuration Register | `0x00000000` |
| `+0x010` | [[LPTIM1_CR|CR]] | Control Register | `0x00000000` |
| `+0x014` | [[LPTIM1_CMP|CMP]] | Compare Register | `0x00000000` |
| `+0x018` | [[LPTIM1_ARR|ARR]] | Autoreload Register | `0x00000001` |
| `+0x01C` | [[LPTIM1_CNT|CNT]] | Counter Register | `0x00000000` |
| `+0x020` | [[LPTIM1_OR|OR]] | option register | `0x00000000` |
| `+0x024` | [[LPTIM1_CFGR2|CFGR2]] | configuration register 2 | `0x00000000` |
| `+0x028` | [[LPTIM1_RCR|RCR]] | repetition register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Low-Power Timer]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
