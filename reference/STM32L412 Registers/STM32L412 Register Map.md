---
tags: [reference, index, stm32l412]
status: stub
gen: a03e76eab1d2
---
# STM32L412 Register Map

Every peripheral on the STM32L412 (the course's NUCLEO-L412KB), with its base address. Each peripheral note lists its registers; each register note lists its bit fields.

| Peripheral | Base | Description | Group |
|---|---|---|---|
| [[STM32L412 TIM2|TIM2]] | `0x40000000` | General-purpose-timers | TIM |
| [[STM32L412 TIM6|TIM6]] | `0x40001000` | Basic-timers | TIM |
| [[STM32L412 RTC|RTC]] | `0x40002800` | Real-time clock | RTC |
| [[STM32L412 WWDG|WWDG]] | `0x40002C00` | System window watchdog | WWDG |
| [[STM32L412 IWDG|IWDG]] | `0x40003000` | Independent watchdog | IWDG |
| [[STM32L412 SPI2|SPI2]] | `0x40003800` | Serial peripheral interface/Inter-IC sound | SPI |
| [[STM32L412 USART2|USART2]] | `0x40004400` | Universal synchronous asynchronous receiver transmitter | USART |
| [[STM32L412 USART3|USART3]] | `0x40004800` | Universal synchronous asynchronous receiver transmitter | USART |
| [[STM32L412 I2C1|I2C1]] | `0x40005400` | Inter-integrated circuit | I2C |
| [[STM32L412 I2C2|I2C2]] | `0x40005800` | Inter-integrated circuit | I2C |
| [[STM32L412 I2C3|I2C3]] | `0x40005C00` | Inter-integrated circuit | I2C |
| [[STM32L412 CRS|CRS]] | `0x40006000` | Clock recovery system | CRS |
| [[STM32L412 USB_FS|USB_FS]] | `0x40006800` | Universal serial bus full-speed device interface | USB |
| [[STM32L412 USB_SRAM|USB_SRAM]] | `0x40006C00` | Universal serial bus full-speed device interface | USB |
| [[STM32L412 PWR|PWR]] | `0x40007000` | Power control | PWR |
| [[STM32L412 OPAMP|OPAMP]] | `0x40007800` | Operational amplifiers | OPAMP |
| [[STM32L412 LPTIM1|LPTIM1]] | `0x40007C00` | Low power timer | LPTIM |
| [[STM32L412 LPUART1|LPUART1]] | `0x40008000` | Universal synchronous asynchronous receiver transmitter | USART |
| [[STM32L412 LPTIM2|LPTIM2]] | `0x40009400` | Low power timer | LPTIM |
| [[STM32L412 SYSCFG|SYSCFG]] | `0x40010000` | System configuration controller | SYSCFG |
| [[STM32L412 COMP|COMP]] | `0x40010200` | Comparator | COMP |
| [[STM32L412 EXTI|EXTI]] | `0x40010400` | External interrupt/event controller | EXTI |
| [[STM32L412 FIREWALL|FIREWALL]] | `0x40011C00` | Firewall | Firewall |
| [[STM32L412 TIM1|TIM1]] | `0x40012C00` | Advanced-timers | TIM |
| [[STM32L412 SPI1|SPI1]] | `0x40013000` | Serial peripheral interface/Inter-IC sound | SPI |
| [[STM32L412 USART1|USART1]] | `0x40013800` | Universal synchronous asynchronous receiver transmitter | USART |
| [[STM32L412 TIM15|TIM15]] | `0x40014000` | General purpose timers | TIM |
| [[STM32L412 TIM16|TIM16]] | `0x40014400` | General purpose timers | TIM |
| [[STM32L412 DMA1|DMA1]] | `0x40020000` | Direct memory access controller | DMA |
| [[STM32L412 DMA2|DMA2]] | `0x40020400` | Direct memory access controller | DMA |
| [[STM32L412 RCC|RCC]] | `0x40021000` | Reset and clock control | RCC |
| [[STM32L412 FLASH|FLASH]] | `0x40022000` | Flash | Flash |
| [[STM32L412 CRC|CRC]] | `0x40023000` | Cyclic redundancy check calculation unit | CRC |
| [[STM32L412 TSC|TSC]] | `0x40024000` | Touch sensing controller | TSC |
| [[STM32L412 GPIOA|GPIOA]] | `0x48000000` | General-purpose I/Os | GPIO |
| [[STM32L412 GPIOB|GPIOB]] | `0x48000400` | General-purpose I/Os | GPIO |
| [[STM32L412 GPIOC|GPIOC]] | `0x48000800` | General-purpose I/Os | GPIO |
| [[STM32L412 GPIOD|GPIOD]] | `0x48000C00` | General-purpose I/Os | GPIO |
| [[STM32L412 GPIOH|GPIOH]] | `0x48001C00` | General-purpose I/Os | GPIO |
| [[STM32L412 ADC1|ADC1]] | `0x50040000` | Analog-to-Digital Converter | ADC |
| [[STM32L412 ADC2|ADC2]] | `0x50040100` | Analog-to-Digital Converter | ADC |
| [[STM32L412 ADC12_Common|ADC12_Common]] | `0x50040300` | Analog-to-Digital Converter | ADC |
| [[STM32L412 RNG|RNG]] | `0x50060800` | Random number generator | RNG |
| [[STM32L412 QUADSPI|QUADSPI]] | `0xA0001000` | QuadSPI interface | QUADSPI |
| [[STM32L412 DBGMCU|DBGMCU]] | `0xE0042000` | MCU debug component | DBGMCU |

## Related
- [[Memory Map]]
- [[Memory-Mapped Register]]
- [[Reference Manual]]
- [[SVD File]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
