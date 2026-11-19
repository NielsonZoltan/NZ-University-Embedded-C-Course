---
tags: [reference, peripheral, stm32l412, tim]
status: stub
gen: 977f6cad2c3a
---
# STM32L412 TIM2

**General-purpose-timers** (TIM2)

| | |
|---|---|
| Base address | `0x40000000` |
| Group | TIM |
| Interrupts | [[TIM2_IRQn]] |
| In C (CMSIS) | `TIM2->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[TIM2_CR1|CR1]] | control register 1 | `0x00000000` |
| `+0x004` | [[TIM2_CR2|CR2]] | control register 2 | `0x00000000` |
| `+0x008` | [[TIM2_SMCR|SMCR]] | slave mode control register | `0x00000000` |
| `+0x00C` | [[TIM2_DIER|DIER]] | DMA/Interrupt enable register | `0x00000000` |
| `+0x010` | [[TIM2_SR|SR]] | status register | `0x00000000` |
| `+0x014` | [[TIM2_EGR|EGR]] | event generation register | `0x00000000` |
| `+0x018` | [[TIM2_CCMR1_Output|CCMR1_Output]] | capture/compare mode register 1 (output mode) | `0x00000000` |
| `+0x018` | [[TIM2_CCMR1_Input|CCMR1_Input]] | capture/compare mode register 1 (input mode) | `0x00000000` |
| `+0x01C` | [[TIM2_CCMR2_Output|CCMR2_Output]] | capture/compare mode register 2 (output mode) | `0x00000000` |
| `+0x01C` | [[TIM2_CCMR2_Input|CCMR2_Input]] | capture/compare mode register 2 (input mode) | `0x00000000` |
| `+0x020` | [[TIM2_CCER|CCER]] | capture/compare enable register | `0x00000000` |
| `+0x024` | [[TIM2_CNT|CNT]] | counter | `0x00000000` |
| `+0x028` | [[TIM2_PSC|PSC]] | prescaler | `0x00000000` |
| `+0x02C` | [[TIM2_ARR|ARR]] | auto-reload register | `0xFFFFFFFF` |
| `+0x034` | [[TIM2_CCR1|CCR1]] | capture/compare register 1 | `0x00000000` |
| `+0x038` | [[TIM2_CCR2|CCR2]] | capture/compare register 2 | `0x00000000` |
| `+0x03C` | [[TIM2_CCR3|CCR3]] | capture/compare register 3 | `0x00000000` |
| `+0x040` | [[TIM2_CCR4|CCR4]] | capture/compare register 4 | `0x00000000` |
| `+0x048` | [[TIM2_DCR|DCR]] | DMA control register | `0x00000000` |
| `+0x04C` | [[TIM2_DMAR|DMAR]] | DMA address for full transfer | `0x00000000` |
| `+0x050` | [[TIM2_OR1|OR1]] | TIM2 option register 1 | `0x00000000` |
| `+0x060` | [[TIM2_OR2|OR2]] | TIM2 option register 2 | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Timer]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
