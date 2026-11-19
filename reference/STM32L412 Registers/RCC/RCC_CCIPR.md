---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 1dc14de01a14
---
# RCC_CCIPR

**CCIPR**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x088` |
| Address | RCC: `0x40021088` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->CCIPR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [29:28] | [[RCC_CCIPR.ADCSEL|ADCSEL]] | read-write | ADCSEL |
| [27:26] | [[RCC_CCIPR.CLK48SEL|CLK48SEL]] | read-write | 48 MHz clock source selection |
| [21:20] | [[RCC_CCIPR.LPTIM2SEL|LPTIM2SEL]] | read-write | Low power timer 2 clock source selection |
| [19:18] | [[RCC_CCIPR.LPTIM1SEL|LPTIM1SEL]] | read-write | Low power timer 1 clock source selection |
| [17:16] | [[RCC_CCIPR.I2C3SEL|I2C3SEL]] | read-write | I2C3 clock source selection |
| [15:14] | [[RCC_CCIPR.I2C2SEL|I2C2SEL]] | read-write | I2C2 clock source selection |
| [13:12] | [[RCC_CCIPR.I2C1SEL|I2C1SEL]] | read-write | I2C1 clock source selection |
| [11:10] | [[RCC_CCIPR.LPUART1SEL|LPUART1SEL]] | read-write | LPUART1 clock source selection |
| [5:4] | [[RCC_CCIPR.USART3SEL|USART3SEL]] | read-write | USART3 clock source selection |
| [3:2] | [[RCC_CCIPR.USART2SEL|USART2SEL]] | read-write | USART2 clock source selection |
| [1:0] | [[RCC_CCIPR.USART1SEL|USART1SEL]] | read-write | USART1 clock source selection |

## Driver functions that use it
[[LL_RCC_GetADCClockSource]], [[LL_RCC_GetDFSDMClockSource]], [[LL_RCC_GetI2CClockSource]], [[LL_RCC_GetLPTIMClockSource]], [[LL_RCC_GetLPUARTClockSource]], [[LL_RCC_GetRNGClockSource]], [[LL_RCC_GetSAIClockSource]], [[LL_RCC_GetSDMMCClockSource]], [[LL_RCC_GetSWPMIClockSource]], [[LL_RCC_GetUARTClockSource]], [[LL_RCC_GetUSARTClockSource]], [[LL_RCC_GetUSBClockSource]], [[LL_RCC_SetADCClockSource]], [[LL_RCC_SetDFSDMClockSource]], [[LL_RCC_SetI2CClockSource]], [[LL_RCC_SetLPTIMClockSource]], [[LL_RCC_SetLPUARTClockSource]], [[LL_RCC_SetRNGClockSource]], [[LL_RCC_SetSAIClockSource]], [[LL_RCC_SetSDMMCClockSource]], [[LL_RCC_SetSWPMIClockSource]], [[LL_RCC_SetUARTClockSource]], [[LL_RCC_SetUSARTClockSource]], [[LL_RCC_SetUSBClockSource]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
