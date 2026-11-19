---
tags: [reference, peripheral, stm32l412, pwr]
status: stub
gen: 16794a43af4e
---
# STM32L412 PWR

**Power control** (PWR)

| | |
|---|---|
| Base address | `0x40007000` |
| Group | PWR |
| In C (CMSIS) | `PWR->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[PWR_CR1|CR1]] | Power control register 1 | `0x00000200` |
| `+0x004` | [[PWR_CR2|CR2]] | Power control register 2 | `0x00000000` |
| `+0x008` | [[PWR_CR3|CR3]] | Power control register 3 | `0x00008000` |
| `+0x00C` | [[PWR_CR4|CR4]] | Power control register 4 | `0x00000000` |
| `+0x010` | [[PWR_SR1|SR1]] | Power status register 1 | `0x00000000` |
| `+0x014` | [[PWR_SR2|SR2]] | Power status register 2 | `0x00000000` |
| `+0x018` | [[PWR_SCR|SCR]] | Power status clear register | `0x00000000` |
| `+0x020` | [[PWR_PUCRA|PUCRA]] | Power Port A pull-up control register | `0x00000000` |
| `+0x024` | [[PWR_PDCRA|PDCRA]] | Power Port A pull-down control register | `0x00000000` |
| `+0x028` | [[PWR_PUCRB|PUCRB]] | Power Port B pull-up control register | `0x00000000` |
| `+0x02C` | [[PWR_PDCRB|PDCRB]] | Power Port B pull-down control register | `0x00000000` |
| `+0x030` | [[PWR_PUCRC|PUCRC]] | Power Port C pull-up control register | `0x00000000` |
| `+0x034` | [[PWR_PDCRC|PDCRC]] | Power Port C pull-down control register | `0x00000000` |
| `+0x038` | [[PWR_PUCRD|PUCRD]] | Power Port D pull-up control register | `0x00000000` |
| `+0x03C` | [[PWR_PDCRD|PDCRD]] | Power Port D pull-down control register | `0x00000000` |
| `+0x040` | [[PWR_PUCRE|PUCRE]] | Power Port E pull-up control register | `0x00000000` |
| `+0x044` | [[PWR_PDCRE|PDCRE]] | Power Port E pull-down control register | `0x00000000` |
| `+0x058` | [[PWR_PUCRH|PUCRH]] | Power Port H pull-up control register | `0x00000000` |
| `+0x05C` | [[PWR_PDCRH|PDCRH]] | Power Port H pull-down control register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Power Control (PWR)]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
