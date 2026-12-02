---
tags: [reference, peripheral, stm32l412, tsc]
status: stub
gen: 01b449ea05c5
---
# STM32L412 TSC

**Touch sensing controller** (TSC)

| | |
|---|---|
| Base address | `0x40024000` |
| Group | TSC |
| Interrupts | [[TSC_IRQn]] |
| In C (CMSIS) | `TSC->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[TSC_CR|CR]] | control register | `0x00000000` |
| `+0x004` | [[TSC_IER|IER]] | interrupt enable register | `0x00000000` |
| `+0x008` | [[TSC_ICR|ICR]] | interrupt clear register | `0x00000000` |
| `+0x00C` | [[TSC_ISR|ISR]] | interrupt status register | `0x00000000` |
| `+0x010` | [[TSC_IOHCR|IOHCR]] | I/O hysteresis control register | `0xFFFFFFFF` |
| `+0x018` | [[TSC_IOASCR|IOASCR]] | I/O analog switch control register | `0x00000000` |
| `+0x020` | [[TSC_IOSCR|IOSCR]] | I/O sampling control register | `0x00000000` |
| `+0x028` | [[TSC_IOCCR|IOCCR]] | I/O channel control register | `0x00000000` |
| `+0x030` | [[TSC_IOGCSR|IOGCSR]] | I/O group control status register | `0x00000000` |
| `+0x034` | [[TSC_IOG1CR|IOG1CR]] | I/O group x counter register | `0x00000000` |
| `+0x038` | [[TSC_IOG2CR|IOG2CR]] | I/O group x counter register | `0x00000000` |
| `+0x03C` | [[TSC_IOG3CR|IOG3CR]] | I/O group x counter register | `0x00000000` |
| `+0x040` | [[TSC_IOG4CR|IOG4CR]] | I/O group x counter register | `0x00000000` |
| `+0x044` | [[TSC_IOG5CR|IOG5CR]] | I/O group x counter register | `0x00000000` |
| `+0x048` | [[TSC_IOG6CR|IOG6CR]] | I/O group x counter register | `0x00000000` |
| `+0x04C` | [[TSC_IOG7CR|IOG7CR]] | I/O group x counter register | `0x00000000` |
| `+0x050` | [[TSC_IOG8CR|IOG8CR]] | I/O group x counter register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Touch Sensing Controller]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
