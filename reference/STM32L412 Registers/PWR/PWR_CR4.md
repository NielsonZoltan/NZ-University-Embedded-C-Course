---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 2c36dc71ac8a
---
# PWR_CR4

**Power control register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x00C` |
| Address | PWR: `0x4000700C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->CR4` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [13] | [[PWR_CR4.EXT_SMPS_ON|EXT_SMPS_ON]] | read-write | External SMPS On |
| [9] | [[PWR_CR4.VBRS|VBRS]] | read-write | VBAT battery charging resistor selection |
| [8] | [[PWR_CR4.VBE|VBE]] | read-write | VBAT battery charging enable |
| [4] | [[PWR_CR4.WP5|WP5]] | read-write | Wakeup pin WKUP5 polarity |
| [3] | [[PWR_CR4.WP4|WP4]] | read-write | Wakeup pin WKUP4 polarity |
| [2] | [[PWR_CR4.WP3|WP3]] | read-write | Wakeup pin WKUP3 polarity |
| [1] | [[PWR_CR4.WP2|WP2]] | read-write | Wakeup pin WKUP2 polarity |
| [0] | [[PWR_CR4.WP1|WP1]] | read-write | Wakeup pin WKUP1 polarity |

## Driver functions that use it
[[LL_PWR_DisableBatteryCharging]], [[LL_PWR_DisableExtSMPS_0V95]], [[LL_PWR_EnableBatteryCharging]], [[LL_PWR_EnableExtSMPS_0V95]], [[LL_PWR_GetBattChargResistor]], [[LL_PWR_IsEnabledBatteryCharging]], [[LL_PWR_IsEnabledExtSMPS_0V95]], [[LL_PWR_IsWakeUpPinPolarityLow]], [[LL_PWR_SetBattChargResistor]], [[LL_PWR_SetWakeUpPinPolarityHigh]], [[LL_PWR_SetWakeUpPinPolarityLow]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
