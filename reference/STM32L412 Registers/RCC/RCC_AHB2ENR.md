---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: e18258e7b462
---
# RCC_AHB2ENR

**AHB2 peripheral clock enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x04C` |
| Address | RCC: `0x4002104C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB2ENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [18] | [[RCC_AHB2ENR.RNGEN|RNGEN]] | read-write | Random Number Generator clock enable |
| [13] | [[RCC_AHB2ENR.ADCEN|ADCEN]] | read-write | ADC clock enable |
| [7] | [[RCC_AHB2ENR.GPIOHEN|GPIOHEN]] | read-write | IO port H clock enable |
| [2] | [[RCC_AHB2ENR.GPIOCEN|GPIOCEN]] | read-write | IO port C clock enable |
| [1] | [[RCC_AHB2ENR.GPIOBEN|GPIOBEN]] | read-write | IO port B clock enable |
| [0] | [[RCC_AHB2ENR.GPIOAEN|GPIOAEN]] | read-write | IO port A clock enable |

## Driver functions that use it
[[LL_AHB2_GRP1_DisableClock]], [[LL_AHB2_GRP1_EnableClock]], [[LL_AHB2_GRP1_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
