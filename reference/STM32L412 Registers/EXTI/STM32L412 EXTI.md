---
tags: [reference, peripheral, stm32l412, exti]
status: stub
gen: 264d0be4e0d9
---
# STM32L412 EXTI

**External interrupt/event controller** (EXTI)

| | |
|---|---|
| Base address | `0x40010400` |
| Group | EXTI |
| Interrupts | [[PVD_PVM_IRQn]], [[EXTI0_IRQn]], [[EXTI1_IRQn]], [[EXTI2_IRQn]], [[EXTI3_IRQn]], [[EXTI4_IRQn]], [[EXTI9_5_IRQn]], [[EXTI15_10_IRQn]] |
| In C (CMSIS) | `EXTI->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[EXTI_IMR1|IMR1]] | Interrupt mask register | `0xFF820000` |
| `+0x004` | [[EXTI_EMR1|EMR1]] | Event mask register | `0x00000000` |
| `+0x008` | [[EXTI_RTSR1|RTSR1]] | Rising Trigger selection register | `0x00000000` |
| `+0x00C` | [[EXTI_FTSR1|FTSR1]] | Falling Trigger selection register | `0x00000000` |
| `+0x010` | [[EXTI_SWIER1|SWIER1]] | Software interrupt event register | `0x00000000` |
| `+0x014` | [[EXTI_PR1|PR1]] | Pending register | `0x00000000` |
| `+0x020` | [[EXTI_IMR2|IMR2]] | Interrupt mask register | `0x00000087` |
| `+0x024` | [[EXTI_EMR2|EMR2]] | Event mask register | `0x00000000` |
| `+0x028` | [[EXTI_RTSR2|RTSR2]] | Rising Trigger selection register | `0x00000000` |
| `+0x02C` | [[EXTI_FTSR2|FTSR2]] | Falling Trigger selection register | `0x00000000` |
| `+0x030` | [[EXTI_SWIER2|SWIER2]] | Software interrupt event register | `0x00000000` |
| `+0x034` | [[EXTI_PR2|PR2]] | Pending register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
