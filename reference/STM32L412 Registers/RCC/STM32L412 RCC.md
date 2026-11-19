---
tags: [reference, peripheral, stm32l412, rcc]
status: stub
gen: d6ba42ad1851
---
# STM32L412 RCC

**Reset and clock control** (RCC)

| | |
|---|---|
| Base address | `0x40021000` |
| Group | RCC |
| In C (CMSIS) | `RCC->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[RCC_CR|CR]] | Clock control register | `0x00000000` |
| `+0x004` | [[RCC_ICSCR|ICSCR]] | Internal clock sources calibration register | `0x00000000` |
| `+0x008` | [[RCC_CFGR|CFGR]] | Clock configuration register | `0x00000000` |
| `+0x00C` | [[RCC_PLLCFGR|PLLCFGR]] | PLL configuration register | `0x00001000` |
| `+0x018` | [[RCC_CIER|CIER]] | Clock interrupt enable register | `0x00000000` |
| `+0x01C` | [[RCC_CIFR|CIFR]] | Clock interrupt flag register | `0x00000000` |
| `+0x020` | [[RCC_CICR|CICR]] | Clock interrupt clear register | `0x00000000` |
| `+0x028` | [[RCC_AHB1RSTR|AHB1RSTR]] | AHB1 peripheral reset register | `0x00000000` |
| `+0x02C` | [[RCC_AHB2RSTR|AHB2RSTR]] | AHB2 peripheral reset register | `0x00000000` |
| `+0x030` | [[RCC_AHB3RSTR|AHB3RSTR]] | AHB3 peripheral reset register | `0x00000000` |
| `+0x038` | [[RCC_APB1RSTR1|APB1RSTR1]] | APB1 peripheral reset register 1 | `0x00000000` |
| `+0x03C` | [[RCC_APB1RSTR2|APB1RSTR2]] | APB1 peripheral reset register 2 | `0x00000000` |
| `+0x040` | [[RCC_APB2RSTR|APB2RSTR]] | APB2 peripheral reset register | `0x00000000` |
| `+0x048` | [[RCC_AHB1ENR|AHB1ENR]] | AHB1 peripheral clock enable register | `0x00000100` |
| `+0x04C` | [[RCC_AHB2ENR|AHB2ENR]] | AHB2 peripheral clock enable register | `0x00000000` |
| `+0x050` | [[RCC_AHB3ENR|AHB3ENR]] | AHB3 peripheral clock enable register | `0x00000000` |
| `+0x058` | [[RCC_APB1ENR1|APB1ENR1]] | APB1ENR1 | `0x00000400` |
| `+0x05C` | [[RCC_APB1ENR2|APB1ENR2]] | APB1 peripheral clock enable register 2 | `0x00000000` |
| `+0x060` | [[RCC_APB2ENR|APB2ENR]] | APB2ENR | `0x00000000` |
| `+0x068` | [[RCC_AHB1SMENR|AHB1SMENR]] | AHB1 peripheral clocks enable in Sleep and Stop modes register | `0x00000000` |
| `+0x06C` | [[RCC_AHB2SMENR|AHB2SMENR]] | AHB2 peripheral clocks enable in Sleep and Stop modes register | `0x0005229F` |
| `+0x070` | [[RCC_AHB3SMENR|AHB3SMENR]] | AHB3 peripheral clocks enable in Sleep and Stop modes register | `0x00000100` |
| `+0x078` | [[RCC_APB1SMENR1|APB1SMENR1]] | APB1SMENR1 | `0xF7E6CE31` |
| `+0x07C` | [[RCC_APB1SMENR2|APB1SMENR2]] | APB1 peripheral clocks enable in Sleep and Stop modes register 2 | `0x00000025` |
| `+0x080` | [[RCC_APB2SMENR|APB2SMENR]] | APB2SMENR | `0x02357C01` |
| `+0x088` | [[RCC_CCIPR|CCIPR]] | CCIPR | `0x00000000` |
| `+0x090` | [[RCC_BDCR|BDCR]] | BDCR | `0x00000000` |
| `+0x094` | [[RCC_CSR|CSR]] | CSR | `0x0C000600` |
| `+0x098` | [[RCC_CRRCR|CRRCR]] | Clock recovery RC register | `0x00000000` |
| `+0x09C` | [[RCC_CCIPR2|CCIPR2]] | Peripherals independent clock configuration register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Reset and Clock Control]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
