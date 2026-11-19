---
tags: [reference, peripheral, stm32l412, gpio]
status: stub
gen: 9b01e27ba35c
---
# STM32L412 GPIOH

**General-purpose I/Os** (GPIOH)

| | |
|---|---|
| Base address | `0x48001C00` |
| Group | GPIO |
| In C (CMSIS) | `GPIOH->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[GPIOH_MODER|MODER]] | GPIO port mode register | `0x0000000F` |
| `+0x004` | [[GPIOH_OTYPER|OTYPER]] | GPIO port output type register | `0x00000000` |
| `+0x008` | [[GPIOH_OSPEEDR|OSPEEDR]] | GPIO port output speed register | `0x00000000` |
| `+0x00C` | [[GPIOH_PUPDR|PUPDR]] | GPIO port pull-up/pull-down register | `0x00000000` |
| `+0x010` | [[GPIOH_IDR|IDR]] | GPIO port input data register | `0x00000000` |
| `+0x014` | [[GPIOH_ODR|ODR]] | GPIO port output data register | `0x00000000` |
| `+0x018` | [[GPIOH_BSRR|BSRR]] | GPIO port bit set/reset register | `0x00000000` |
| `+0x01C` | [[GPIOH_LCKR|LCKR]] | GPIO port configuration lock register | `0x00000000` |
| `+0x020` | [[GPIOH_AFRL|AFRL]] | GPIO alternate function low register | `0x00000000` |
| `+0x024` | [[GPIOH_AFRH|AFRH]] | GPIO alternate function high register | `0x00000000` |
| `+0x028` | [[GPIOH_BRR|BRR]] | GPIO port bit reset register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[GPIO]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
