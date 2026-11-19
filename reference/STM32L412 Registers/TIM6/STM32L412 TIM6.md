---
tags: [reference, peripheral, stm32l412, tim]
status: stub
gen: 4af1ff820cbf
---
# STM32L412 TIM6

**Basic-timers** (TIM6)

| | |
|---|---|
| Base address | `0x40001000` |
| Group | TIM |
| In C (CMSIS) | `TIM6->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[TIM6_CR1|CR1]] | control register 1 | `0x00000000` |
| `+0x004` | [[TIM6_CR2|CR2]] | control register 2 | `0x00000000` |
| `+0x00C` | [[TIM6_DIER|DIER]] | DMA/Interrupt enable register | `0x00000000` |
| `+0x010` | [[TIM6_SR|SR]] | status register | `0x00000000` |
| `+0x014` | [[TIM6_EGR|EGR]] | event generation register | `0x00000000` |
| `+0x024` | [[TIM6_CNT|CNT]] | counter | `0x00000000` |
| `+0x028` | [[TIM6_PSC|PSC]] | prescaler | `0x00000000` |
| `+0x02C` | [[TIM6_ARR|ARR]] | auto-reload register | `0x0000FFFF` |

## Related
- [[STM32L412 Register Map]]
- [[Timer]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
