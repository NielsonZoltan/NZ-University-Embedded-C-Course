---
tags: [reference, peripheral, stm32l412, gpio]
status: stub
gen: 2c4a629a061a
---
# STM32L412 GPIOD

**General-purpose I/Os** (GPIOD)

| | |
|---|---|
| Base address | `0x48000C00` |
| Group | GPIO |
| Same registers as | [[STM32L412 GPIOC|GPIOC]] |
| In C (CMSIS) | `GPIOD->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[GPIOC_MODER|MODER]] | GPIO port mode register | `0xFFFFFFFF` |
| `+0x004` | [[GPIOC_OTYPER|OTYPER]] | GPIO port output type register | `0x00000000` |
| `+0x008` | [[GPIOC_OSPEEDR|OSPEEDR]] | GPIO port output speed register | `0x00000000` |
| `+0x00C` | [[GPIOC_PUPDR|PUPDR]] | GPIO port pull-up/pull-down register | `0x00000000` |
| `+0x010` | [[GPIOC_IDR|IDR]] | GPIO port input data register | `0x00000000` |
| `+0x014` | [[GPIOC_ODR|ODR]] | GPIO port output data register | `0x00000000` |
| `+0x018` | [[GPIOC_BSRR|BSRR]] | GPIO port bit set/reset register | `0x00000000` |
| `+0x01C` | [[GPIOC_LCKR|LCKR]] | GPIO port configuration lock register | `0x00000000` |
| `+0x020` | [[GPIOC_AFRL|AFRL]] | GPIO alternate function low register | `0x00000000` |
| `+0x024` | [[GPIOC_AFRH|AFRH]] | GPIO alternate function high register | `0x00000000` |
| `+0x028` | [[GPIOC_BRR|BRR]] | GPIO port bit reset register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[GPIO]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
