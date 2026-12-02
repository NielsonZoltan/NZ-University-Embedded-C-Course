---
tags: [reference, peripheral, stm32l412, dma]
status: stub
gen: b4b3118719bf
---
# STM32L412 DMA2

**Direct memory access controller** (DMA2)

| | |
|---|---|
| Base address | `0x40020400` |
| Group | DMA |
| Same registers as | [[STM32L412 DMA1|DMA1]] |
| Interrupts | [[DMA2_Channel1_IRQn]], [[DMA2_Channel2_IRQn]], [[DMA2_Channel3_IRQn]], [[DMA2_Channel4_IRQn]], [[DMA2_Channel5_IRQn]], [[DMA2_Channel6_IRQn]], [[DMA2_Channel7_IRQn]] |
| In C (CMSIS) | `DMA2->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[DMA1_ISR|ISR]] | interrupt status register | `0x00000000` |
| `+0x004` | [[DMA1_IFCR|IFCR]] | interrupt flag clear register | `0x00000000` |
| `+0x008` | [[DMA1_CCR1|CCR1]] | channel x configuration register | `0x00000000` |
| `+0x00C` | [[DMA1_CNDTR1|CNDTR1]] | channel x number of data register | `0x00000000` |
| `+0x010` | [[DMA1_CPAR1|CPAR1]] | channel x peripheral address register | `0x00000000` |
| `+0x014` | [[DMA1_CMAR1|CMAR1]] | channel x memory address register | `0x00000000` |
| `+0x01C` | [[DMA1_CCR2|CCR2]] | channel x configuration register | `0x00000000` |
| `+0x020` | [[DMA1_CNDTR2|CNDTR2]] | channel x number of data register | `0x00000000` |
| `+0x024` | [[DMA1_CPAR2|CPAR2]] | channel x peripheral address register | `0x00000000` |
| `+0x028` | [[DMA1_CMAR2|CMAR2]] | channel x memory address register | `0x00000000` |
| `+0x030` | [[DMA1_CCR3|CCR3]] | channel x configuration register | `0x00000000` |
| `+0x034` | [[DMA1_CNDTR3|CNDTR3]] | channel x number of data register | `0x00000000` |
| `+0x038` | [[DMA1_CPAR3|CPAR3]] | channel x peripheral address register | `0x00000000` |
| `+0x03C` | [[DMA1_CMAR3|CMAR3]] | channel x memory address register | `0x00000000` |
| `+0x044` | [[DMA1_CCR4|CCR4]] | channel x configuration register | `0x00000000` |
| `+0x048` | [[DMA1_CNDTR4|CNDTR4]] | channel x number of data register | `0x00000000` |
| `+0x04C` | [[DMA1_CPAR4|CPAR4]] | channel x peripheral address register | `0x00000000` |
| `+0x050` | [[DMA1_CMAR4|CMAR4]] | channel x memory address register | `0x00000000` |
| `+0x058` | [[DMA1_CCR5|CCR5]] | channel x configuration register | `0x00000000` |
| `+0x05C` | [[DMA1_CNDTR5|CNDTR5]] | channel x number of data register | `0x00000000` |
| `+0x060` | [[DMA1_CPAR5|CPAR5]] | channel x peripheral address register | `0x00000000` |
| `+0x064` | [[DMA1_CMAR5|CMAR5]] | channel x memory address register | `0x00000000` |
| `+0x06C` | [[DMA1_CCR6|CCR6]] | channel x configuration register | `0x00000000` |
| `+0x070` | [[DMA1_CNDTR6|CNDTR6]] | channel x number of data register | `0x00000000` |
| `+0x074` | [[DMA1_CPAR6|CPAR6]] | channel x peripheral address register | `0x00000000` |
| `+0x078` | [[DMA1_CMAR6|CMAR6]] | channel x memory address register | `0x00000000` |
| `+0x080` | [[DMA1_CCR7|CCR7]] | channel x configuration register | `0x00000000` |
| `+0x084` | [[DMA1_CNDTR7|CNDTR7]] | channel x number of data register | `0x00000000` |
| `+0x088` | [[DMA1_CPAR7|CPAR7]] | channel x peripheral address register | `0x00000000` |
| `+0x08C` | [[DMA1_CMAR7|CMAR7]] | channel x memory address register | `0x00000000` |
| `+0x0A8` | [[DMA1_CSELR|CSELR]] | channel selection register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[DMA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
