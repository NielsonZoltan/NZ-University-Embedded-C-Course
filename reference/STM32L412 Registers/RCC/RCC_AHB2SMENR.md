---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: c11c829d36fd
---
# RCC_AHB2SMENR

**AHB2 peripheral clocks enable in Sleep and Stop modes register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x06C` |
| Address | RCC: `0x4002106C` |
| Reset value | `0x0005229F` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB2SMENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [18] | [[RCC_AHB2SMENR.RNGSMEN|RNGSMEN]] | read-write | Random Number Generator clocks enable during Sleep and Stop modes |
| [13] | [[RCC_AHB2SMENR.ADCFSSMEN|ADCFSSMEN]] | read-write | ADC clocks enable during Sleep and Stop modes |
| [9] | [[RCC_AHB2SMENR.SRAM2SMEN|SRAM2SMEN]] | read-write | SRAM2 interface clocks enable during Sleep and Stop modes |
| [7] | [[RCC_AHB2SMENR.GPIOHSMEN|GPIOHSMEN]] | read-write | IO port H clocks enable during Sleep and Stop modes |
| [3] | [[RCC_AHB2SMENR.GPIODSMEN|GPIODSMEN]] | read-write | IO port D clocks enable during Sleep and Stop modes |
| [2] | [[RCC_AHB2SMENR.GPIOCSMEN|GPIOCSMEN]] | read-write | IO port C clocks enable during Sleep and Stop modes |
| [1] | [[RCC_AHB2SMENR.GPIOBSMEN|GPIOBSMEN]] | read-write | IO port B clocks enable during Sleep and Stop modes |
| [0] | [[RCC_AHB2SMENR.GPIOASMEN|GPIOASMEN]] | read-write | IO port A clocks enable during Sleep and Stop modes |

## Driver functions that use it
[[LL_AHB2_GRP1_DisableClockStopSleep]], [[LL_AHB2_GRP1_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
