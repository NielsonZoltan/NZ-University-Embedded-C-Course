---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 6c7cbe108b63
---
# RCC_APB1SMENR1

**APB1SMENR1**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x078` |
| Address | RCC: `0x40021078` |
| Reset value | `0xF7E6CE31` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1SMENR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RCC_APB1SMENR1.LPTIM1SMEN|LPTIM1SMEN]] | read-write | Low power timer 1 clocks enable during Sleep and Stop modes |
| [30] | [[RCC_APB1SMENR1.OPAMPSMEN|OPAMPSMEN]] | read-write | OPAMP interface clocks enable during Sleep and Stop modes |
| [28] | [[RCC_APB1SMENR1.PWRSMEN|PWRSMEN]] | read-write | Power interface clocks enable during Sleep and Stop modes |
| [26] | [[RCC_APB1SMENR1.USBFSSMEN|USBFSSMEN]] | read-write | USB FS clock enable during Sleep and Stop modes |
| [24] | [[RCC_APB1SMENR1.CRSSMEN|CRSSMEN]] | read-write | CRS clock enable during Sleep and Stop modes |
| [23] | [[RCC_APB1SMENR1.I2C3SMEN|I2C3SMEN]] | read-write | I2C3 clocks enable during Sleep and Stop modes |
| [22] | [[RCC_APB1SMENR1.I2C2SMEN|I2C2SMEN]] | read-write | I2C2 clocks enable during Sleep and Stop modes |
| [21] | [[RCC_APB1SMENR1.I2C1SMEN|I2C1SMEN]] | read-write | I2C1 clocks enable during Sleep and Stop modes |
| [18] | [[RCC_APB1SMENR1.USART3SMEN|USART3SMEN]] | read-write | USART3 clocks enable during Sleep and Stop modes |
| [17] | [[RCC_APB1SMENR1.USART2SMEN|USART2SMEN]] | read-write | USART2 clocks enable during Sleep and Stop modes |
| [14] | [[RCC_APB1SMENR1.SPI2SMEN|SPI2SMEN]] | read-write | SPI2 clocks enable during Sleep and Stop modes |
| [11] | [[RCC_APB1SMENR1.WWDGSMEN|WWDGSMEN]] | read-write | Window watchdog clocks enable during Sleep and Stop modes |
| [10] | [[RCC_APB1SMENR1.RTCAPBSMEN|RTCAPBSMEN]] | read-write | RTC APB clock enable during Sleep and Stop modes |
| [4] | [[RCC_APB1SMENR1.TIM6SMEN|TIM6SMEN]] | read-write | TIM6 timer clocks enable during Sleep and Stop modes |
| [0] | [[RCC_APB1SMENR1.TIM2SMEN|TIM2SMEN]] | read-write | TIM2 timer clocks enable during Sleep and Stop modes |

## Driver functions that use it
[[LL_APB1_GRP1_DisableClockStopSleep]], [[LL_APB1_GRP1_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
