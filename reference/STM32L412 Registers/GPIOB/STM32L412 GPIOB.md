---
tags: [reference, peripheral, stm32l412, gpio]
status: stub
gen: 0c01075ae3ea
---
# STM32L412 GPIOB

**General-purpose I/Os** (GPIOB)

| | |
|---|---|
| Base address | `0x48000400` |
| Group | GPIO |
| In C (CMSIS) | `GPIOB->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[GPIOB_MODER|MODER]] | GPIO port mode register | `0xFFFFFEBF` |
| `+0x004` | [[GPIOB_OTYPER|OTYPER]] | GPIO port output type register | `0x00000000` |
| `+0x008` | [[GPIOB_OSPEEDR|OSPEEDR]] | GPIO port output speed register | `0x00000000` |
| `+0x00C` | [[GPIOB_PUPDR|PUPDR]] | GPIO port pull-up/pull-down register | `0x00000100` |
| `+0x010` | [[GPIOB_IDR|IDR]] | GPIO port input data register | `0x00000000` |
| `+0x014` | [[GPIOB_ODR|ODR]] | GPIO port output data register | `0x00000000` |
| `+0x018` | [[GPIOB_BSRR|BSRR]] | GPIO port bit set/reset register | `0x00000000` |
| `+0x01C` | [[GPIOB_LCKR|LCKR]] | GPIO port configuration lock register | `0x00000000` |
| `+0x020` | [[GPIOB_AFRL|AFRL]] | GPIO alternate function low register | `0x00000000` |
| `+0x024` | [[GPIOB_AFRH|AFRH]] | GPIO alternate function high register | `0x00000000` |
| `+0x028` | [[GPIOB_BRR|BRR]] | GPIO port bit reset register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[GPIO]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
