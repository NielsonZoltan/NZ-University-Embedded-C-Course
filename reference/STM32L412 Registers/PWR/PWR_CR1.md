---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 52d6b31bf87e
---
# PWR_CR1

**Power control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x000` |
| Address | PWR: `0x40007000` |
| Reset value | `0x00000200` |
| Access | read-write |
| In C (CMSIS) | `PWR->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[PWR_CR1.LPR|LPR]] | read-write | Low-power run |
| [10:9] | [[PWR_CR1.VOS|VOS]] | read-write | Voltage scaling range selection |
| [8] | [[PWR_CR1.DBP|DBP]] | read-write | Disable backup domain write protection |
| [2:0] | [[PWR_CR1.LPMS|LPMS]] | read-write | Low-power mode selection |

## Driver functions that use it
[[LL_PWR_DisableBkUpAccess]], [[LL_PWR_DisableLowPowerRunMode]], [[LL_PWR_DisableSRAM3Retention]], [[LL_PWR_EnableBkUpAccess]], [[LL_PWR_EnableLowPowerRunMode]], [[LL_PWR_EnableSRAM3Retention]], [[LL_PWR_EnterLowPowerRunMode]], [[LL_PWR_ExitLowPowerRunMode]], [[LL_PWR_GetPowerMode]], [[LL_PWR_GetRegulVoltageScaling]], [[LL_PWR_IsEnabledBkUpAccess]], [[LL_PWR_IsEnabledLowPowerRunMode]], [[LL_PWR_IsEnabledSRAM3Retention]], [[LL_PWR_SetPowerMode]], [[LL_PWR_SetRegulVoltageScaling]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
