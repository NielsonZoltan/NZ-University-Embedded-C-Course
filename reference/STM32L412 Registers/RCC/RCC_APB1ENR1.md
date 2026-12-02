---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 349cc7655b42
---
# RCC_APB1ENR1

**APB1ENR1**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x058` |
| Address | RCC: `0x40021058` |
| Reset value | `0x00000400` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1ENR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RCC_APB1ENR1.LPTIM1EN|LPTIM1EN]] | read-write | Low power timer 1 clock enable |
| [30] | [[RCC_APB1ENR1.OPAMPEN|OPAMPEN]] | read-write | OPAMP interface clock enable |
| [28] | [[RCC_APB1ENR1.PWREN|PWREN]] | read-write | Power interface clock enable |
| [26] | [[RCC_APB1ENR1.USBF|USBF]] | read-write | USB FS clock enable |
| [24] | [[RCC_APB1ENR1.CRSEN|CRSEN]] | read-write | CRS clock enable |
| [23] | [[RCC_APB1ENR1.I2C3EN|I2C3EN]] | read-write | I2C3 clock enable |
| [22] | [[RCC_APB1ENR1.I2C2EN|I2C2EN]] | read-write | I2C2 clock enable |
| [21] | [[RCC_APB1ENR1.I2C1EN|I2C1EN]] | read-write | I2C1 clock enable |
| [18] | [[RCC_APB1ENR1.USART3EN|USART3EN]] | read-write | USART3 clock enable |
| [17] | [[RCC_APB1ENR1.USART2EN|USART2EN]] | read-write | USART2 clock enable |
| [14] | [[RCC_APB1ENR1.SPI2EN|SPI2EN]] | read-write | SPI2 clock enable |
| [11] | [[RCC_APB1ENR1.WWDGEN|WWDGEN]] | read-write | Window watchdog clock enable |
| [10] | [[RCC_APB1ENR1.RTCAPBEN|RTCAPBEN]] | read-write | RTC APB clock enable |
| [4] | [[RCC_APB1ENR1.TIM6EN|TIM6EN]] | read-write | TIM6 timer clock enable |
| [0] | [[RCC_APB1ENR1.TIM2EN|TIM2EN]] | read-write | TIM2 timer clock enable |

## Driver functions that use it
[[LL_APB1_GRP1_DisableClock]], [[LL_APB1_GRP1_EnableClock]], [[LL_APB1_GRP1_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
