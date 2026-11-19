---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 50e1c45c1ce8
---
# RCC_AHB2RSTR

**AHB2 peripheral reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x02C` |
| Address | RCC: `0x4002102C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB2RSTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [18] | [[RCC_AHB2RSTR.RNGRST|RNGRST]] | read-write | Random number generator reset |
| [13] | [[RCC_AHB2RSTR.ADCRST|ADCRST]] | read-write | ADC reset |
| [7] | [[RCC_AHB2RSTR.GPIOHRST|GPIOHRST]] | read-write | IO port H reset |
| [2] | [[RCC_AHB2RSTR.GPIOCRST|GPIOCRST]] | read-write | IO port C reset |
| [1] | [[RCC_AHB2RSTR.GPIOBRST|GPIOBRST]] | read-write | IO port B reset |
| [0] | [[RCC_AHB2RSTR.GPIOARST|GPIOARST]] | read-write | IO port A reset |

## Driver functions that use it
[[LL_AHB2_GRP1_ForceReset]], [[LL_AHB2_GRP1_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
