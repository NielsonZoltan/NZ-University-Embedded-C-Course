---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: ad476089aa17
---
# RCC_APB1RSTR1

**APB1 peripheral reset register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x038` |
| Address | RCC: `0x40021038` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1RSTR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RCC_APB1RSTR1.LPTIM1RST|LPTIM1RST]] | read-write | Low Power Timer 1 reset |
| [30] | [[RCC_APB1RSTR1.OPAMPRST|OPAMPRST]] | read-write | OPAMP interface reset |
| [28] | [[RCC_APB1RSTR1.PWRRST|PWRRST]] | read-write | Power interface reset |
| [26] | [[RCC_APB1RSTR1.USBFSRST|USBFSRST]] | read-write | USB FS reset |
| [24] | [[RCC_APB1RSTR1.CRSRST|CRSRST]] | read-write | CRS reset |
| [23] | [[RCC_APB1RSTR1.I2C3RST|I2C3RST]] | read-write | I2C3 reset |
| [22] | [[RCC_APB1RSTR1.I2C2RST|I2C2RST]] | read-write | I2C2 reset |
| [21] | [[RCC_APB1RSTR1.I2C1RST|I2C1RST]] | read-write | I2C1 reset |
| [18] | [[RCC_APB1RSTR1.USART3RST|USART3RST]] | read-write | USART3 reset |
| [17] | [[RCC_APB1RSTR1.USART2RST|USART2RST]] | read-write | USART2 reset |
| [14] | [[RCC_APB1RSTR1.SPI2RST|SPI2RST]] | read-write | SPI2 reset |
| [4] | [[RCC_APB1RSTR1.TIM6RST|TIM6RST]] | read-write | TIM6 timer reset |
| [0] | [[RCC_APB1RSTR1.TIM2RST|TIM2RST]] | read-write | TIM2 timer reset |

## Driver functions that use it
[[LL_APB1_GRP1_ForceReset]], [[LL_APB1_GRP1_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
