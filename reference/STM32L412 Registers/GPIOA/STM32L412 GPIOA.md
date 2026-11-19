---
tags: [reference, peripheral, stm32l412, gpio]
status: stub
gen: a7365412aab8
---
# STM32L412 GPIOA

**General-purpose I/Os** (GPIOA)

| | |
|---|---|
| Base address | `0x48000000` |
| Group | GPIO |
| Interrupts | [[USART3_IRQn]] |
| In C (CMSIS) | `GPIOA->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[GPIOA_MODER|MODER]] | GPIO port mode register | `0xABFFFFFF` |
| `+0x004` | [[GPIOA_OTYPER|OTYPER]] | GPIO port output type register | `0x00000000` |
| `+0x008` | [[GPIOA_OSPEEDR|OSPEEDR]] | GPIO port output speed register | `0x0C000000` |
| `+0x00C` | [[GPIOA_PUPDR|PUPDR]] | GPIO port pull-up/pull-down register | `0x64000000` |
| `+0x010` | [[GPIOA_IDR|IDR]] | GPIO port input data register | `0x00000000` |
| `+0x014` | [[GPIOA_ODR|ODR]] | GPIO port output data register | `0x00000000` |
| `+0x018` | [[GPIOA_BSRR|BSRR]] | GPIO port bit set/reset register | `0x00000000` |
| `+0x01C` | [[GPIOA_LCKR|LCKR]] | GPIO port configuration lock register | `0x00000000` |
| `+0x020` | [[GPIOA_AFRL|AFRL]] | GPIO alternate function low register | `0x00000000` |
| `+0x024` | [[GPIOA_AFRH|AFRH]] | GPIO alternate function high register | `0x00000000` |
| `+0x028` | [[GPIOA_BRR|BRR]] | GPIO port bit reset register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[GPIO]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
