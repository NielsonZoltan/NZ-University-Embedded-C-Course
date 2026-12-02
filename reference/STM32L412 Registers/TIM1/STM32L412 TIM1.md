---
tags: [reference, peripheral, stm32l412, tim]
status: stub
gen: c102932024f5
---
# STM32L412 TIM1

**Advanced-timers** (TIM1)

| | |
|---|---|
| Base address | `0x40012C00` |
| Group | TIM |
| Interrupts | [[TIM1_TRG_COM_IRQn]], [[TIM1_CC_IRQn]] |
| In C (CMSIS) | `TIM1->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[TIM1_CR1|CR1]] | control register 1 | `0x00000000` |
| `+0x004` | [[TIM1_CR2|CR2]] | control register 2 | `0x00000000` |
| `+0x008` | [[TIM1_SMCR|SMCR]] | slave mode control register | `0x00000000` |
| `+0x00C` | [[TIM1_DIER|DIER]] | DMA/Interrupt enable register | `0x00000000` |
| `+0x010` | [[TIM1_SR|SR]] | status register | `0x00000000` |
| `+0x014` | [[TIM1_EGR|EGR]] | event generation register | `0x00000000` |
| `+0x018` | [[TIM1_CCMR1_Output|CCMR1_Output]] | capture/compare mode register 1 (output mode) | `0x00000000` |
| `+0x018` | [[TIM1_CCMR1_Input|CCMR1_Input]] | capture/compare mode register 1 (input mode) | `0x00000000` |
| `+0x01C` | [[TIM1_CCMR2_Output|CCMR2_Output]] | capture/compare mode register 2 (output mode) | `0x00000000` |
| `+0x01C` | [[TIM1_CCMR2_Input|CCMR2_Input]] | capture/compare mode register 2 (input mode) | `0x00000000` |
| `+0x020` | [[TIM1_CCER|CCER]] | capture/compare enable register | `0x00000000` |
| `+0x024` | [[TIM1_CNT|CNT]] | counter | `0x00000000` |
| `+0x028` | [[TIM1_PSC|PSC]] | prescaler | `0x00000000` |
| `+0x02C` | [[TIM1_ARR|ARR]] | auto-reload register | `0x0000FFFF` |
| `+0x030` | [[TIM1_RCR|RCR]] | repetition counter register | `0x00000000` |
| `+0x034` | [[TIM1_CCR1|CCR1]] | capture/compare register 1 | `0x00000000` |
| `+0x038` | [[TIM1_CCR2|CCR2]] | capture/compare register 2 | `0x00000000` |
| `+0x03C` | [[TIM1_CCR3|CCR3]] | capture/compare register 3 | `0x00000000` |
| `+0x040` | [[TIM1_CCR4|CCR4]] | capture/compare register 4 | `0x00000000` |
| `+0x044` | [[TIM1_BDTR|BDTR]] | break and dead-time register | `0x00000000` |
| `+0x048` | [[TIM1_DCR|DCR]] | DMA control register | `0x00000000` |
| `+0x04C` | [[TIM1_DMAR|DMAR]] | DMA address for full transfer | `0x00000000` |
| `+0x050` | [[TIM1_OR1|OR1]] | DMA address for full transfer | `0x00000000` |
| `+0x054` | [[TIM1_CCMR3_Output|CCMR3_Output]] | capture/compare mode register 2 (output mode) | `0x00000000` |
| `+0x058` | [[TIM1_CCR5|CCR5]] | capture/compare register 4 | `0x00000000` |
| `+0x05C` | [[TIM1_CCR6|CCR6]] | capture/compare register 4 | `0x00000000` |
| `+0x060` | [[TIM1_OR2|OR2]] | DMA address for full transfer | `0x00000001` |
| `+0x064` | [[TIM1_OR3|OR3]] | DMA address for full transfer | `0x00000001` |

## Related
- [[STM32L412 Register Map]]
- [[Timer]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
